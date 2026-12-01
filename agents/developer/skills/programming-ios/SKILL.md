---
name: programming-ios
title: "iOS App Development with SwiftUI and UIKit"
description: "Build and review iPhone and iPad apps with SwiftUI and UIKit. Test state restoration, persistence and performance on the devices your app supports."
license: Apache-2.0
compatibility: "Requires Xcode and the project's supported iOS SDK/deployment target; newer frameworks require availability checks."
capabilities: programming-swift
rules:
  - match((?i)\b(?:build|implement|develop|debug|fix|test|profile|review|port|ship|create|make|update|write|optimi[sz]e)\b.{0,65}\b(?:ios|ipados|iphone|ipad)\s+(?:(?:native|mobile|swiftui)\s+)?(?:app(?:lication)?s?|screens?|widgets?|views?|simulator|windows?)\b)
  - match((?i)\b(?:build|implement|develop|debug|test|port|ship|create|make|write|adapt)\b.{0,45}\b(?:apps?|screens?|views?|widgets?)\s+(?:for|to|on)\s+(?:the\s+)?(?:ios|ipados|iphone|ipad)\b)
  - match((?i)\buikit\b.{0,45}\b(?:views?|controllers?|layout|integration|bug|tests?|crash|focus|window|refactor)\b|\b(?:implement|debug|fix|migrate|bridge|refactor)\b.{0,50}\buikit\b)
  - match((?i)\b(?:ios|ipados|iphone|ipad)\s+(?:app\s+)?(?:development|implementation|lifecycle|deployment|sdk|crash|migration|performance|restoration)\b)
---

## Overview

Use for iPhone and iPad app implementation and review. Preserve existing UI and persistence choices; improve state ownership, lifecycle behavior, and platform integration without imposing a new architecture.

## Mental model

Views render state; owners decide its lifetime. Durable data, scene state, and temporary UI state are different concerns. A newer SDK does not raise the deployment target, and an app task is not a guarantee of background execution.

## Platform gate

December 1, 2026 baseline: Apple's release feed lists Xcode 27.2 (27B52) and iOS and iPadOS 27.2.1 as released; 27.3 is a beta track, not the shipping baseline. At each upgrade check the release feed and SDK matrix, then record `xcodebuild -version`, `xcodebuild -showsdks`, the scheme's `IPHONEOS_DEPLOYMENT_TARGET` and Swift language mode from `xcodebuild -showBuildSettings`. Distinguish the host, build SDK, runtime and minimum OS. For an adoption decision, cite the Apple symbol page and its availability on this platform (DocC JSON under `metadata.platforms` when the page requires JavaScript). Compare it with the project target, not the host OS. Record the scheme, build configuration and test destination; a successful build with a new SDK is not a successful run on the oldest supported OS. If no matching SDK or runtime is available, report documented availability separately from checks not run.

Observation and SwiftData require iOS 17+; NavigationStack requires iOS 16+. Use `#available` only where supported older systems need a deliberate compatible implementation. Do not add speculative fallback trees for unsupported OS versions, or raise minimum deployment versions as incidental cleanup. Recheck Apple's live SDK submission requirements when preparing a release.

## State and UI ownership

- For supported SwiftUI code, use `@Observable` for observation, `@State` to own a model's stable view lifetime, and `@Bindable` only when bindings are needed. Observation alone does not imply MainActor isolation; declare UI-state isolation deliberately.
- Keep existing ObservableObject/UIKit implementations where they satisfy the task. Don't create a view model, protocol, or separate package for every view; extract logic when ownership, reuse, or testing warrants it.
- Give lists stable domain identifiers. Avoid generating UUIDs in computed view data or using array indices as identity for reorderable items; incorrect identity corrupts selection and local state.
- Express navigation as route values when useful. Validate deep links as untrusted input and reconcile restored routes with current authentication/data; restoration is not authorization.
- Use native controls and system surfaces so current platform styling and accessibility work together. For iOS 26 Liquid Glass, avoid recreating system materials or applying glass to every content surface. Check contrast, reduced transparency/motion, Dynamic Type, and keyboard/VoiceOver behavior.
- Support iPad resizing and multiple scenes. Keep per-window selection/navigation separate from shared domain state; don't assume a single active window or fixed screen dimensions.

## Tasks and persistence

- Use `.task(id:)` for asynchronous work whose lifetime follows a view and input. SwiftUI requests cancellation when that lifetime ends or the ID changes; work must cooperate, and stale results still need protection before updating state.
- Keep UI mutation on its intended actor. `Task {}` and async functions are not automatic background execution; move heavy computation through a deliberate concurrency boundary, not arbitrary detached tasks.
- For work surviving a screen, choose a longer-lived owner. Use supported background APIs for system-managed execution; don't assume a task keeps running after suspension or termination.
- SwiftData is an option, not a mandatory replacement for Core Data or an existing store. Make container/context ownership explicit; transfer identifiers or detached values between concurrency domains instead of sharing live context-bound models.
- Persist meaningful mutations at an explicit success boundary. Treat save/migration errors as errors; don't silently recreate the store or substitute an in-memory container in production.
- Version schemas when evolution requires it and test migration from real prior schemas. Automatic lightweight migration handles only compatible changes. CloudKit adds schema and entitlement constraints; do not assume local uniqueness or immediate cross-device consistency.

## System boundaries and checks

- Inject side-effect boundaries where substitution is useful; use concrete types or closures when sufficient. Keep UIKit representables thin and pair observer/delegate setup with teardown.
- StoreKit: distinguish cancellation, pending, and verified success. Grant entitlements only after appropriate verification, process updates/revocations, and finish transactions after delivery; make repeat delivery safe.
- App Intents and widgets run with their own lifecycle constraints. Revalidate authorization and durable state; don't depend on an open app scene or in-memory singleton.
- Request permissions at the relevant user action. Handle denial explicitly and store secrets in Keychain; inspect required-reason APIs and SDK privacy manifests for the actual dependencies.
- Use existing unit tests for state transitions and focused UI tests for user flows. Previews aid inspection but are not assertions. Verify device-only integration separately from simulator behavior.

## Prove the primary flow

- For a primary/detail layout that must survive rotation or iPad window resizing, consider [ArrangementView](https://developer.apple.com/documentation/swiftui/arrangementview) on iOS/iPadOS 27.1+. Keep a working split/stack layout below that version. Resize mid-edit: selection, draft text and the keyboard focus should survive. A custom toolbar must not obscure a system-reserved region.
- Test one complete journey from a fresh install and one after upgrading a populated store. Cover interrupted edits, denied permissions, offline retry and relaunch. Run the relevant scheme on both the minimum supported simulator and a current runtime; distinguish those results from a real-device pass.
- Pick a measurable user symptom (cold launch to first interaction, scrolling hitches, or battery use). Establish a baseline in a release configuration on representative hardware. Use Instruments to locate the bottleneck, replay the same workload and record the before/after result; simulator timing alone is not device evidence.
- Before a TestFlight or App Store handoff, check the [current upload requirements](https://developer.apple.com/support/upcoming-requirements/), archive the intended scheme and review privacy declarations against actual data collection. Keep archive validation, on-device checks and uploading separate.

## Example

Own an observable editor in its parent; borrow bindings in the child (iOS 17+):

```swift
import SwiftUI
import Observation

@MainActor @Observable final class Draft {
    var title = ""
}

@MainActor struct Editor: View {
    @State private var draft = Draft()
    var body: some View { TitleField(draft: draft) }
}

@MainActor struct TitleField: View {
    @Bindable var draft: Draft
    var body: some View { TextField("Title", text: $draft.title) }
}
```

Creating `Draft()` inside `body` would lose the intended owner and stable lifetime.

## Checklist

- [ ] APIs match deployment targets; beta features are identified.
- [ ] View, scene, task, and durable-data lifetimes are distinct.
- [ ] Cancellation and stale results cannot overwrite current state.
- [ ] Persistence and purchase failures remain visible and recoverable.
- [ ] Accessibility and relevant checks were verified when authorized; limits are stated.

## References

- For language-mode and actor-isolation questions, use the [Swift language guidance](../programming-swift/SKILL.md).

- [Apple release feed](https://developer.apple.com/news/releases/rss/), [SwiftUI updates](https://developer.apple.com/documentation/updates/swiftui) and [measuring app performance](https://developer.apple.com/documentation/xcode/improving-your-app-s-performance).
- [Xcode/SDK matrix](https://developer.apple.com/xcode/system-requirements)
- [Observation migration](https://developer.apple.com/documentation/swiftui/migrating-from-the-observable-object-protocol-to-the-observable-macro)
- [Task cancellation](https://developer.apple.com/documentation/swift/task/cancel())
- [SwiftData](https://developer.apple.com/documentation/swiftdata/) and [CloudKit integration](https://developer.apple.com/documentation/swiftdata/syncing-model-data-across-a-persons-devices)
- [StoreKit transactions](https://developer.apple.com/documentation/storekit/transaction)
- [Liquid Glass](https://developer.apple.com/videos/play/wwdc2025/219/)
