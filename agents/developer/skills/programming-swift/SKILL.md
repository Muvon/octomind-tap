---
name: programming-swift
title: "Swift Best Practices: Concurrency, Actors, Packages"
description: "Swift best practices: concurrency, actor isolation, task cancellation, API design, Swift Package Manager and tests. Use when writing or reviewing Swift."
license: Apache-2.0
compatibility: "Requires the project's Swift toolchain; newer features are gated by compiler, language mode, and target platform."
capabilities: programming-swift
rules:
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(swift))\b) file(Package.swift)
  - match((?i)\b(?:swift\s+(?:code|packages?|compiler|language|concurrency|actors?|tests?|toolchain|functions?|types?|structs?|protocols?|modules?|\d+(?:\.\d+)*|on\s+linux)|(?:write|debug|compile|refactor|migrate|implement|fix|review|build)\b.{0,40}\b(?:in|using)\s+swift|\w+\.swift)\b)
---

## Overview

Use for Swift language, standard library, concurrency and package work; UI frameworks, persistence and distribution belong to their platform context.

As of 2026-12 the current release is Swift 6.4.2; 6.4 shipped in 2026-09. A newer toolchain does not authorize raising `swift-tools-version`, the language mode or a deployment target, or changing isolation and feature settings. Write for the project's oldest supported compiler.

## Mental model

Value semantics control mutation; actor isolation controls access; task structure controls lifetime. None substitutes for another. Code stays on one actor until a measurement shows it is blocked. For a data-race diagnostic, express the isolation that is true now; do not quiet it with an unchecked annotation, a detached task or a refactor.

## Settings that change what code means

Read these per target first; each is set per module, so dependencies can differ.

- Compiler (`swift --version`), `swift-tools-version` and language mode. Swift 6 language mode is opt-in, but a manifest with `swift-tools-version` 6.0 or later enables it for all targets unless `swiftLanguageModes` overrides it; a Swift 6 compiler also compiles Swift 5 mode.
- Default isolation. `-default-isolation MainActor`, or `.defaultIsolation(MainActor.self)` in a manifest (6.2+), makes unannotated declarations main-actor isolated; otherwise the default is `nonisolated`. In such a module an explicit `@MainActor` is redundant and a missing one is not a bug.
- `NonisolatedNonsendingByDefault` (upcoming feature, 6.2+). With it, a nonisolated async function runs on the caller's actor. Without it, the function switches to the global executor. `async` alone does not decide where code runs; this setting does.
- Other upcoming features, such as `ExistentialAny`, `MemberImportVisibility` and `InternalImportsByDefault`.

For a version-sensitive change, cite the release notes or the proposal's "Implemented (Swift x.y)" status; an accepted proposal alone is not a shipped feature. Compile a minimal use in the affected target, or say support is documented but not built.

## What each version allows

- 6.0: opt-in Swift 6 language mode; typed throws; `Mutex` and `Atomic` in `Synchronization`; `sending` parameters and results; access levels on imports (`internal import`); Swift Testing.
- 6.1: `nonisolated` on types and extensions; trailing commas in tuples and in argument, parameter, generic and capture lists; `withTaskGroup` infers the child result type.
- 6.2: default MainActor isolation; `@concurrent`; `nonisolated(nonsending)`; isolated conformances (`@MainActor Equatable`); `isolated deinit`; `Task.immediate`; `InlineArray`; `Span`; opt-in strict memory safety.
- 6.3: `@c`, plus `@implementation` for a function declared in a C header; module selectors (`ModuleA::getValue()`); `Issue.record("...", severity: .warning)` and `try Test.cancel()`.
- 6.4: `withTaskCancellationShield`; `await` inside `defer`; `@diagnose(DeprecatedDeclaration, as: warning, reason: "...")`; `UniqueBox`, `UniqueArray` and `Iterable`; `XCTAssert` inside Swift Testing and `#expect` inside XCTest; Swift Build as SwiftPM's default build system.

Use `InlineArray`, `Span` and the unique containers for a demonstrated storage or borrowing need. Use `@diagnose` only when the diagnostic's cause is understood, and give the reason.

## Isolation and shared state

- Put a global actor on the whole type: a non-Sendable type with one `@MainActor` property, created off the main actor, can never reach it.
- Leave a library's async functions `nonisolated` so the caller decides whether to offload. Mark a function `@concurrent` (6.2+) only for CPU-heavy work such as parsing or image decoding; ordinary async I/O already suspends.
- An actor protects mutable state. One with no stored properties should be a nonisolated async function, and one rarely fits a protocol with synchronous requirements.
- When the API must stay synchronous, guard the state with `Mutex` and `withLock` (6.0+; needs iOS 18 or macOS 15 on Apple platforms) instead of an actor; the type stays checked `Sendable`. Keep the critical section short; waiting threads block.
- An actor method can interleave with other calls at every `await`. Do not reuse a value read from actor state before the suspension, or force-unwrap it after.
- Global-actor-isolated types are already `Sendable`. A non-Sendable type is valid; give its async methods an `isolation: isolated (any Actor)? = #isolation` parameter.
- `@unchecked Sendable` is only for a type that internal locking or a serial queue makes thread-safe. `nonisolated(unsafe)` is only for a variable whose every access is guarded by an external lock or queue. Write the invariant in a comment.
- For a module that has not migrated, use `@preconcurrency import`. Use `MainActor.assumeIsolated` only where a callback is known to arrive on the main actor, and treat it as temporary.
- Do not wait for async work with `DispatchSemaphore` or `DispatchGroup`; it deadlocks eventually.

## Tasks, cancellation and cleanup

- Use `async let` and task groups for work that belongs to the current operation. A `Task { }` inside a loop becomes a task group; use `withDiscardingTaskGroup` when children return nothing. A group starts every child eagerly, so bound large fan-out.
- Make a function `async` rather than wrapping its body in `Task { }` when the caller can await it. Keep the handle of an unstructured task that must be cancelled; `cancel()` only sets a flag.
- `Task { try await work() }` discards the thrown error. Handle it inside the closure or await `value`.
- On 6.2+, prefer a `@concurrent` function called from a plain `Task` over `Task.detached`. A detached task also drops priority and task-local values.
- Cancellation is not a failure. Catch `CancellationError` before other errors and do not retry or report it. A CPU-bound loop sees cancellation only if it calls `Task.checkCancellation()` or reads `Task.isCancelled`. Cancellation does not prove the underlying callback or I/O stopped.
- Resume a continuation exactly once on every path, including early returns and callbacks that may never fire. Use checked variants so a missed or double resume is diagnosed.
- Create streams with `AsyncStream.makeStream(of:)`. Set a buffering policy such as `.bufferingNewest(n)`, finish the continuation on every cleanup path and stop the source in `onTermination`.
- Cleanup that must finish despite cancellation, on 6.4: `defer { await withTaskCancellationShield { await close() } }`, and shield only bounded cleanup. Before 6.4, `await` in `defer` does not compile; call async cleanup on each exit path.

## Values, errors and API design

- A struct that holds a mutable class reference is not an independent value.
- Use generics or `some P` when the concrete type is statically known. `any P` is for heterogeneous storage: a value larger than three words is heap-allocated and calls are dispatched dynamically.
- Use untyped `throws` by default. Typed throws fits three cases: errors handled exhaustively inside one module or package, generic code that only passes through its caller's errors, and Embedded or allocation-free code. One error type today is not a reason: it blocks adding a second failure source.
- Do not hide a failure behind `try?`, a sentinel or an empty collection.
- A force unwrap or `try!` states a precondition the programmer regards as impossible; add a comment that says why. Do not use `fatalError` for a caller-handleable error.
- Document a computed property's complexity unless O(1).
- Read each API at its call site: argument labels carry the meaning, as in `remove(at:)` versus `remove(_:)`. Do not encode the label in the base name, as in `deleteTrack(at:)` beside `delete(track:)`.
- In a library, write `internal import` (6.0+) for a dependency that is not part of the public API, so no public declaration exposes it by accident.
- A library logs mainly at `debug` and `trace`, uses `warning` and `error` sparingly, and reports failures by throwing; the application decides what to log.

## Defaults of generated code to undo

Reviewers report these in machine-written Swift; replace each.

- `Task.sleep(nanoseconds:)` becomes `Task.sleep(for: .seconds(1))`.
- `DispatchQueue.main.async` added to get past a concurrency error becomes correct isolation.
- `@unchecked Sendable`, `Task.detached` or `MainActor.run` added to silence a diagnostic becomes an actor, a value type, a `sending` parameter or a `@MainActor` function called with `await`.
- `String(format: "%.2f", x)` becomes `x.formatted(.number.precision(.fractionLength(2)))` where the deployment target has it.
- An unfamiliar API is confirmed in the documentation or by compiling; invented APIs are a known failure.
- Many types in one file become one primary type per file; large files lengthen builds.
- A test that sleeps to wait for async work awaits the work or uses `confirmation()`.
- A hand-written memberwise `init`, `Equatable`, `Hashable` or `Codable` conformance, or a `CodingKeys` enum whose cases match the property names, becomes the compiler-synthesized one; write it by hand only when it must behave differently.
- A comment that restates the code is deleted; comment only what the code cannot say: a reason, an invariant or a constraint.
- When editing existing code, change only what the task needs and keep the file's naming, layout and idiom; do not reformat, rename, document or modernize the rest.

## Packages and tests

- Preserve the dependency manager and target layout; add a target only for an independently testable boundary.
- Do not hardcode the build output path: Swift Build, the default from 6.4, writes elsewhere; ask `swift build --show-bin-path`. If a package fails only on 6.4, compare with `--build-system native` and report the difference instead of keeping the fallback.
- Follow the existing test framework; do not migrate tests for syntax. Before 6.4, an `XCTAssert` helper called from a Swift Testing test does not report its failure, so do not mix the two there.
- In Swift Testing, a suite's `init` replaces `setUp` and a class or actor suite's `deinit` replaces `tearDown`; `try #require(x)` replaces `XCTUnwrap`; `confirmation()` replaces `XCTestExpectation`. The work must finish before the `confirmation` closure returns: make the code under test `async` or return its `Task` handle.
- Test actor reentrancy, cancellation and invalid input when affected. State which checks ran under the supported toolchain.

## Example

Callers asking for the same URL share one download, and no state read before a suspension is reused after it:

```swift
import Foundation

actor Downloads {
    private var finished: [URL: Data] = [:]
    private var inFlight: [URL: Task<Data, Error>] = [:]

    func data(for url: URL) async throws -> Data {
        if let data = finished[url] { return data }
        if let task = inFlight[url] { return try await task.value }

        let task = Task { try await fetch(url) }
        inFlight[url] = task  // before the first suspension
        defer { inFlight[url] = nil }

        let data = try await task.value
        finished[url] = data  // the local, not a read made before the await
        return data
    }
}
```

`fetch` is the project's download function. The task is unstructured on purpose: other callers may still await it after the first is cancelled.

## Checklist

- [ ] Compiler, language mode, default isolation and upcoming features were read for the target; none was changed.
- [ ] Every feature used exists in the project's minimum Swift version.
- [ ] Every task, continuation and stream has an owner, a cancellation path and an error path.
- [ ] Absence, cancellation and failure remain distinct.
- [ ] No unchecked annotation, detached task or GCD hop was added to silence a diagnostic.
- [ ] Checks run and checks skipped are stated.

## References

- Swift release posts: [6.4](https://www.swift.org/blog/swift-6.4-released/), [6.3](https://www.swift.org/blog/swift-6.3-released/), [6.2](https://www.swift.org/blog/swift-6.2-released/), [6.1](https://www.swift.org/blog/swift-6.1-released/), [6.0](https://www.swift.org/blog/announcing-swift-6/); [release list](https://www.swift.org/install/macos/); [Xcode compiler and language modes](https://developer.apple.com/xcode/system-requirements)
- [SwiftPM 6.4 release notes](https://docs.swift.org/latest/documentation/packagemanagerdocs/6.4/)
- [Swift 6 migration guide](https://www.swift.org/migration/documentation/swift-6-concurrency-migration-guide/incrementaladoption/) and its [source](https://github.com/swiftlang/swift-migration-guide/tree/main/Guide.docc)
- [NonisolatedNonsendingByDefault](https://docs.swift.org/compiler/documentation/diagnostics/nonisolated-nonsending-by-default/)
- [Concurrency in The Swift Programming Language](https://docs.swift.org/swift-book/documentation/the-swift-programming-language/concurrency/)
- Proposals: [SE-0335](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0335-existential-any.md), [SE-0409](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0409-access-level-on-imports.md), [SE-0413](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0413-typed-throws.md), [SE-0433](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0433-mutex.md), [SE-0466](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0466-control-default-actor-isolation.md), [SE-0491](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0491-module-selectors.md), [SE-0493](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0493-defer-async.md), [SE-0504](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0504-task-cancellation-shields.md), [SE-0522](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0522-source-warning-control.md), [ST-0021](https://github.com/swiftlang/swift-evolution/blob/main/proposals/testing/0021-targeted-interoperability-swift-testing-and-xctest.md)
- [API Design Guidelines](https://www.swift.org/documentation/api-design-guidelines/)
- [Embracing Swift concurrency, WWDC25](https://developer.apple.com/videos/play/wwdc2025/268/)
- Matt Massicotte: [Problematic Swift Concurrency Patterns](https://www.massicotte.org/problematic-patterns), [Non-Sendable types](https://www.massicotte.org/non-sendable)
- Paul Hudson: [What to fix in AI-generated Swift code](https://www.hackingwithswift.com/articles/281/what-to-fix-in-ai-generated-swift-code), [Swift Concurrency Agent Skill](https://github.com/twostraws/Swift-Concurrency-Agent-Skill)
- Swift Server Workgroup: [incubation process](https://www.swift.org/sswg/incubation-process.html), [log levels](https://www.swift.org/documentation/server/guides/libraries/log-levels.html)
- swift-format [UseSynthesizedInitializer](https://github.com/swiftlang/swift-format/blob/main/Documentation/RuleDocumentation.md#usesynthesizedinitializer)
- Google engineering practices: [comments](https://google.github.io/eng-practices/review/reviewer/looking-for.html#comments), [small changes](https://google.github.io/eng-practices/review/developer/small-cls.html)
- [Migrating a test from XCTest](https://github.com/swiftlang/swift-testing/blob/main/Sources/Testing/Testing.docc/MigratingFromXCTest.md)
- SwiftLint [unhandled_throwing_task](https://realm.github.io/SwiftLint/unhandled_throwing_task.html)
