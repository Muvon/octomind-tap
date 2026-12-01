---
name: programming-osx
title: "macOS App Development with SwiftUI and AppKit"
description: "Build native Mac apps with SwiftUI and AppKit. Review window restoration, keyboard commands, sandboxed file access and distribution before release."
license: Apache-2.0
compatibility: "Requires Xcode and the project's supported macOS SDK/deployment target; signing tools for distribution."
capabilities: programming-swift
rules:
  - match((?i)\b(?:build|implement|develop|debug|fix|test|profile|review|port|ship|create|make|update|write|optimi[sz]e)\b.{0,65}\b(?:mac|macos|osx|mac\s+os)\s+(?:(?:native|desktop|swiftui|menu[- ]bar)\s+)?(?:app(?:lication)?s?|screens?|widgets?|views?|windows?)\b)
  - match((?i)\b(?:build|implement|develop|debug|test|port|ship|create|make|write|adapt)\b.{0,45}\b(?:apps?|screens?|views?|widgets?|windows?)\s+(?:for|to|on)\s+(?:the\s+)?(?:mac|macos|osx|mac\s+os)\b)
  - match((?i)\bappkit\b.{0,45}\b(?:views?|controllers?|layout|integration|bug|tests?|crash|focus|window|refactor)\b|\b(?:implement|debug|fix|migrate|bridge|refactor)\b.{0,50}\bappkit\b)
  - match((?i)\b(?:mac|macos|osx|mac\s+os)\s+(?:app\s+)?(?:development|implementation|lifecycle|deployment|sdk|crash|migration|performance|restoration)\b)
---

## Overview

Use for native macOS app implementation and review. Focus on windows, commands, files, sandbox boundaries, and distribution; preserve the application's SwiftUI/AppKit architecture and deployment contract.

## Mental model

A Mac app may have many independently focused windows and continue running with none visible. Model document, scene, and process lifetimes separately. File access and helper execution depend on explicit user/system authority, not just a path or process-wide singleton.

## Platform gate

December 1, 2026 baseline: Apple's release feed lists Xcode 27.2 (27B52) and macOS 27.2.1 as released; 27.3 is a beta track, not the shipping baseline. At each upgrade check the release feed and SDK matrix, then record `xcodebuild -version`, `xcodebuild -showsdks`, the scheme's `MACOSX_DEPLOYMENT_TARGET` and Swift language mode from `xcodebuild -showBuildSettings`. Distinguish the host, build SDK, runtime and minimum OS. For an adoption decision, cite the Apple symbol page and its availability on this platform (DocC JSON under `metadata.platforms` when the page requires JavaScript). Compare it with the project target, not the host OS. Record the scheme, build configuration and test destination; a successful build with a new SDK is not a successful run on the oldest supported OS. If no matching SDK or runtime is available, report documented availability separately from checks not run.

MenuBarExtra, NavigationSplitView, and SMAppService are available from macOS 13; Observation and SwiftData from macOS 14. Keep a supported AppKit implementation when it fits. Avoid speculative compatibility layers or raising deployment targets just to use a newer spelling.

## Windows, commands, and UI

- Use WindowGroup for independently instantiable windows, Window for a unique utility window, and DocumentGroup when document ownership fits. Keep window-specific selection, navigation, and drafts out of a process-global model.
- Route commands to the focused scene/selection using focused values or the established responder chain. Disable unavailable actions and provide keyboard shortcuts; don't locate a target with `NSApplication.shared.windows.first`.
- Store scene restoration values separately from documents. `@SceneStorage` is for lightweight restoration, not durable user content. Validate restored identifiers against current files and permissions.
- Use native Table, sidebar, toolbar, Settings, and menu patterns where suitable. Preserve keyboard focus, selection, undo/redo, VoiceOver labels, and resizing; don't port touch-only interaction unchanged.
- Use system controls/materials for macOS 26 styling, applying Liquid Glass to navigation/control surfaces deliberately. Test contrast and reduced transparency instead of layering decorative effects over content.
- Bridge AppKit with representables or hosting views/controllers at a clear boundary. Update existing native objects rather than recreating them on every render; remove observers and break callback ownership cycles during teardown.
- A menu-bar app needs explicit open/settings/quit behavior. `LSUIElement` controls Dock presence; it does not define the entire window-activation policy. Use MenuBarExtra or NSStatusItem according to actual behavior required.

## Files and sandbox boundaries

- Separate App Sandbox from Hardened Runtime: sandbox entitlements constrain resource access; hardened runtime and signing govern execution protections. Direct distribution does not require the same sandbox policy as the Mac App Store.
- Let users select external files through supported panels/document APIs. Persist security-scoped bookmarks when access must survive relaunch; resolve stale bookmarks and refresh them through the documented flow.
- For a security-scoped URL, balance each successful `startAccessingSecurityScopedResource()` with `stopAccessingSecurityScopedResource()`. Keep access active for the whole operation; denial is an error, not a reason to retry through an unrestricted path.
- Use coordinated/document-aware access for externally managed documents. Preserve file contents and surface save conflicts; don't replace an unreadable document with an empty one or delete data to recover from migration failure.
- Store credentials in Keychain. Grant only entitlements needed by the feature; a broadly permissive entitlement is not a fix for an unexplained access failure.

## Helpers, lifecycle, and distribution

- Keep UI state on its intended actor and long-running work outside the UI execution path. Closing a window and quitting the process are distinct events; explicitly own tasks, observers, and subprocesses.
- Use SMAppService for supported login-item/helper registration. Handle enabled, disabled, and approval-required states explicitly; don't repeatedly register to defeat a user's choice. Give XPC services and extensions narrow interfaces and validate requests.
- Don't add privileged helpers or system extensions unless the requested feature requires their privileges. Entitlement eligibility and approval flow must be verified for the actual extension type.
- For direct distribution, follow Developer ID signing, hardened runtime, notarization, and ticket stapling requirements for the artifact. Sign nested code correctly and test the delivered package on a clean machine; local development launch does not prove Gatekeeper behavior.
- Preserve the existing update channel. If updates are part of the task, verify authenticity, compatibility, and recoverable failure; don't add an updater dependency solely as a best-practice recommendation.

## Prove the desktop workflow

- For large file-backed documents consider [ReadableDocument](https://developer.apple.com/documentation/swiftui/readabledocument) on macOS 27+, rather than copying an entire file into memory on open. Choose by measured need; keep the supported document model on older targets. Verify that opening, canceling and reopening a representative large file preserves its contents.
- Exercise two windows on different documents. Switch focus, invoke a menu command, undo, close one window and restore the other. Repeat keyboard-only and with VoiceOver; a passing single-window screenshot cannot establish correct command routing.
- Measure time to first editable window and peak memory during a representative open/save using Instruments in a release configuration. Record hardware, dataset, baseline and result. Check the app's supported architectures and the minimum OS of bundled helpers in the delivered artifact, not just the app target.

## Example

Keep authority alive and guarantee balanced cleanup for a resolved security-scoped URL:

```swift
import Foundation

enum FileAccessError: Error { case denied }

func withFileAccess<T>(
    to url: URL, perform operation: (URL) throws -> T
) throws -> T {
    guard url.startAccessingSecurityScopedResource() else {
        throw FileAccessError.denied
    }
    defer { url.stopAccessingSecurityScopedResource() }
    return try operation(url)
}
```

This helper is for security-scoped URLs; ordinary container URLs use their normal access path. Keep large synchronous I/O out of UI execution.

## Checklist

- [ ] Symbol availability and deployment target agree; beta APIs are identified.
- [ ] Window focus, scene restoration, and document ownership are explicit.
- [ ] File access, cleanup, denial, and save conflicts are handled.
- [ ] Helpers and distribution use the intended entitlements and lifecycle.
- [ ] Relevant sandbox, UI, and distribution checks ran when authorized; limits are stated.

## References

- For language-mode and actor-isolation questions, use the [Swift language guidance](../programming-swift/SKILL.md).

- [Apple release feed](https://developer.apple.com/news/releases/rss/), [SwiftUI updates](https://developer.apple.com/documentation/updates/swiftui) and [measuring app performance](https://developer.apple.com/documentation/xcode/improving-your-app-s-performance).
- [Xcode/SDK matrix](https://developer.apple.com/xcode/system-requirements)
- [Security-scoped access](https://developer.apple.com/documentation/foundation/url/startaccessingsecurityscopedresource())
- [SMAppService](https://developer.apple.com/documentation/servicemanagement/smappservice)
- [Notarization](https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution)
- [Distribution testing](https://developer.apple.com/documentation/xcode/packaging-mac-software-for-distribution)
- [Liquid Glass](https://developer.apple.com/videos/play/wwdc2025/219/)
