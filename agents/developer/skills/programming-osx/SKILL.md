---
name: programming-osx
title: "macOS App Development: SwiftUI and AppKit"
description: "macOS app development with SwiftUI and AppKit: windows and commands, AppKit bridging, sandboxed files, XPC helpers, signing, notarization and updates."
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

Use for native Mac app code: scenes, menus, AppKit bridging, sandboxed files, helpers, signing and distribution. Swift language rules are out of scope.

As of 2026-12 the shipping toolchain is Xcode 27.2 (27B52, Swift 6.4) and macOS 27.2.1; 27.3 is in beta. Xcode 27 runs only on Apple silicon Macs with macOS 26.6 or later and builds for deployment targets macOS 12 through 27. A newer toolchain does not authorize raising `MACOSX_DEPLOYMENT_TARGET` or changing project settings: sandbox, hardened runtime, entitlements, architectures, project file format. First read the target's deployment target, entitlements and scenes. Check each API's availability on its symbol page against the deployment target, not the host OS. A new-SDK build does not prove a run on the oldest supported OS.

## Mental model

A Mac app has many independently focused windows and runs with none open, so document, window and process lifetimes differ. The right to read a file or start a helper comes from a grant tied to the app's code signature and entitlements, never from a path. Many behaviors depend on the linked SDK, not the running OS: a newer Xcode changes them without a code change.

## What each macOS version allows

Use an API only when the deployment target reaches it, or guard it.

- 12 and 13: return `true` from `applicationSupportsSecureRestorableState(_:)`.
- 13: `MenuBarExtra`, `Window`, `NavigationSplitView`, `SMAppService` (`SMLoginItemSetEnabled` and `SMJobBless` are deprecated from 13), `NSXPCConnection.setCodeSigningRequirement(_:)`.
- 14: Observation, SwiftData, `SettingsLink`, `openSettings`, `NSApplication.activate()`, `XPCSession`. Linked on the 14 SDK, `NSView.clipsToBounds` defaults to `false`. Entering another app's sandbox container prompts the user.
- 15: `defaultLaunchBehavior(_:)`, `restorationBehavior(_:)`. App group containers are protected. Users can no longer Control-click past Gatekeeper.
- 26: Liquid Glass (`glassEffect(_:in:)`, `NSGlassEffectView`), `XPCPeerRequirement`. Linked on the 26 SDK, `URLSession` requires TLS 1.2 by default. On macOS 26, `NSLog` string arguments are redacted in the unified log (use `Logger`).
- 27: `Document`, `ReadableDocument` and `WritableDocument` replace the deprecated `FileDocument` and `ReferenceFileDocument`; prefer `Document` for new code, the old protocols remain available. `activate(ignoringOtherApps:)` is deprecated; the macOS 14 AppKit notes already say not to use it. Linked on the 27 SDK, menus hide item images. Gesture recognizers run only in the first hit-tested view hierarchy. Another team's containers are denied without a prompt, `launchd` refuses quarantined property lists, and installer packages without `hostArchitecture` default to arm64. Intel-only code stops running in macOS 28, legacy games excepted.
- Xcode 27: `ARCHS_STANDARD` drops x86_64 once the deployment target is 27. `@State` is a macro: give a property a default value or assign it in `init`, not both. Xcode 27.2 adds an opt-in JSON `.xcproj` project format.

## Windows, scenes and commands

- Choose a scene per window role: `WindowGroup` (many windows), `Window` (one), `DocumentGroup`, `Settings`, `MenuBarExtra`. An app whose primary scene is `Window` quits when it closes. Keep selection, navigation and drafts per window.
- Route menu commands to the active window: publish its state with `focusedSceneValue`, read it with `@FocusedValue` inside `Commands`, and disable the command when the value is nil. Never target `NSApplication.shared.windows.first`.
- Keep every menu item visible; disable it when inapplicable.
- Add a standard menu item with SwiftUI's built-in command sets, such as `SidebarCommands()`, before writing a custom command.
- An action that edits user content registers with the window's undo manager.
- Give icons to all or none of a menu group. On the 27 SDK an item keeps its image only with `preferredImageVisibility` (AppKit) or `.labelStyle(.titleAndIcon)` (SwiftUI); use them for items that name an object.
- Declare a `Settings` scene: it supplies the app-menu item and Command-Comma. Open it from code with `SettingsLink` or `openSettings`, not the private `showSettingsWindow:` selector.
- A menu bar extra shows a menu unless a menu cannot hold the feature. Let the user remove it (`isInserted`); an app that lives only in the menu bar terminates when they do. `LSUIElement` only hides the Dock icon. Activation is a request the system may refuse; do not assume a window became key after `NSApp.activate()`.
- SwiftUI restores windows on launch; set `.restorationBehavior(.disabled)` on About and other transient windows. `@SceneStorage` holds small view state only: it dies with the window and must not hold model data or secrets.
- AppKit restoration: set `isRestorable` and a `restorationClass`, encode identifiers (not document data), call `invalidateRestorableState()` when they change, and call the restore completion handler on every path: AppKit waits for each window.
- A sheet blocks quit by default. Set `preventsApplicationTerminationWhenModal` to `false` on sheets that guard no unsaved data, so restart can quit.
- Standard controls get Liquid Glass without code. Remove custom bar backgrounds and sidebar `NSVisualEffectView` instances that cover it, and limit custom glass (`NSGlassEffectView` with a `contentView`) to a few controls. Test with Reduce Transparency.

## AppKit input and bridging

- Replace `mouseDown` overrides and tracking loops with the dedicated API: selection delegate callbacks, `menu(for:)`, dragging delegate methods, control events, gesture recognizers.
- A custom `NSGestureRecognizer` overrides `location(in:)` and always reaches a terminal state; on macOS 27 the base implementation returns zero. The `NSGestureRecognizerCrashOnMissingOverrides` default finds gaps.
- A control that ignores clicks usually sits under a sibling view: resize it, or for an overlay return `nil` from `hitTest(_:)`.
- Set `autorecalculatesKeyViewLoop` on windows whose views change; otherwise the Tab order is yours to maintain.
- Views no longer clip: in `draw(_:)` fill `bounds`, not `dirtyRect`, and hide a subtree with `isHidden`, not a zero-size parent.
- Bridge at one edge: create the AppKit object in `makeNSView`, update it in `updateNSView`, remove observers in `dismantleNSView`.

## Files, sandbox and secrets

- App Sandbox limits which resources the process reaches; Hardened Runtime blocks code injection and is required for notarization. Direct distribution does not require the sandbox.
- A URL from an open or save panel arrives with access already started: call `stopAccessingSecurityScopedResource()` when finished. A URL resolved from a stored bookmark has no access until `startAccessingSecurityScopedResource()` returns `true`. Each unbalanced start leaks kernel resources.
- Persist access with a `.withSecurityScope` bookmark (plus `.securityScopeAllowOnlyReadAccess` when reading is enough) and replace the stored data when it resolves stale. To hand a file to an XPC service or helper, send a bookmark created with no options.
- Reach an app group container only through `containerURL(forSecurityApplicationGroupIdentifier:)`. For a Developer ID app the group identifier starts with the Team ID or is in the provisioning profile; otherwise the system prompts or denies.
- A command-line helper inside a sandboxed app carries just `com.apple.security.app-sandbox` and `com.apple.security.inherit`, is embedded in `Contents/MacOS`, and is built without `get-task-allow`.
- Put entitlements on executables only; do not apply them to library code. A denied access is an error to report, not a reason for a broader entitlement.
- Store secrets with `SecItem` and `kSecUseDataProtectionKeychain`; that needs a keychain access group authorized by a provisioning profile, and existing file-based items or a daemon must stay file-based.
- Surface save conflicts. Never replace an unreadable document with an empty one, and never delete data or start a fresh store to recover from a failed migration; report the failure.
- Validate a restored identifier (bookmark, saved path, document URL) against the current file and permissions: on a missing file or failed access, show an error and clear the stale entry; no silent `return` or `try?`.
- Keep large synchronous file reads off the main actor: move them to a background task and hop back for UI updates.
- Coordinate access to files other processes can change with `NSFileCoordinator`.

## Helpers and XPC

- Register login items, agents and daemons with `SMAppService`. Ship agent and daemon plists in `Contents/Library/LaunchAgents` or `Contents/Library/LaunchDaemons` with `BundleProgram`.
- Read `status` before relying on a helper. On `.requiresApproval` explain what the helper does and offer `SMAppService.openSystemSettingsLoginItems()`. A daemon starts only after an administrator approves it. Do not re-register over the user's choice.
- Constrain the peer before the connection resumes: `setCodeSigningRequirement(_:)` on `NSXPCConnection`, or an `XPCPeerRequirement` such as `.isFromSameTeam(andMatchesSigningIdentifier:)` on `XPCSession` and `XPCListener`. Validate every request.
- Add a privileged helper or system extension only when the feature needs it.

## Signing, notarization and updates

- Sign from the inside out, one `codesign` call per code item. Do not sign with `--deep`: it applies one set of entitlements to everything and skips code in odd places.
- For Developer ID add `--timestamp` to every item, and `-o runtime` plus `--entitlements` only to main executables. Give a bare tool an identifier with `-i`. Do not run `codesign` under `sudo`.
- Copy and archive with `ditto` (`ditto -c -k --keepParent`); `cp` breaks framework symlinks.
- Sign each container too: the installer package with the Developer ID Installer identity, the disk image with the Developer ID Application identity and its own identifier.
- Notarize with `xcrun notarytool submit <file> --keychain-profile <name> --wait`; `altool` stopped working for this on 2023-11-01. Read `notarytool log` even on success. Run `xcrun stapler staple`; a zip cannot be stapled, so staple its contents and zip again.
- Test the delivered container on a Mac that never ran the product; a local launch does not prove Gatekeeper. On first launch Gatekeeper may run the app from a randomized path: never reach files outside the bundle by relative path. Check the architectures and minimum OS of bundled helpers too.
- An updater writes new code to a temporary file and renames it over the old one. Overwriting signed code in place crashes later with `Code Signature Invalid`.
- Keep the project's update channel; add no updater unasked. With Sparkle: EdDSA-signed archives (`SUPublicEDKey`), HTTPS, and in a sandboxed app the Installer XPC service (`SUEnableInstallerLauncherService`).

## Defaults of generated code to undo

- Legacy Objective-C-era API where a current replacement exists, and AppKit where the project's SwiftUI covers the need. Check the symbol page for deprecation; stay in the project's framework.
- A comment that repeats the statement below it. Comment only a reason, constraint or caveat the code cannot show.
- Edits beyond the task: change only the needed lines, follow the file's style, keep refactoring and restyling separate.
- A manager type, protocol, custom error, option or async variant the task did not ask for.
- Hand-rolled display formatting, such as byte-count unit math. Use Foundation formatters: `ByteCountFormatter` or `.formatted(.byteCount(style: .file))`.
- A guessed `xcodebuild` command. Run `xcodebuild -list`, then build with a listed `-scheme` and `-destination 'platform=macOS'`.

## Example

Resolve a stored bookmark, hand back refreshed data when it is stale, and keep start and stop balanced:

```swift
import Foundation

enum FileAccessError: Error { case denied }

func withBookmarkedFile<T>(
    _ bookmark: inout Data, perform work: (URL) throws -> T
) throws -> T {
    var isStale = false
    let url = try URL(
        resolvingBookmarkData: bookmark, options: .withSecurityScope,
        relativeTo: nil, bookmarkDataIsStale: &isStale)
    // Resolving a stored bookmark does not extend the sandbox.
    guard url.startAccessingSecurityScopedResource() else {
        throw FileAccessError.denied
    }
    // An unbalanced start leaks kernel resources until relaunch.
    defer { url.stopAccessingSecurityScopedResource() }
    if isStale {
        bookmark = try url.bookmarkData(options: .withSecurityScope)
    }
    return try work(url)
}
```

## Checklist

- [ ] APIs are available at the deployment target or guarded; no project setting changed.
- [ ] Two windows on different documents exercised: focus, menu command, undo, close, relaunch; keyboard only and with VoiceOver.
- [ ] Security-scoped access balanced, stale bookmarks refreshed, denial and save conflicts surfaced.
- [ ] Every `SMAppService` status handled; XPC peers constrained.
- [ ] Release artifact signed inside out, notarized, stapled, opened on a clean Mac; checks not run are stated.

## References

- Versions: [feed](https://developer.apple.com/news/releases/rss/releases.rss), [support](https://developer.apple.com/support/xcode/), Xcode [27](https://developer.apple.com/documentation/xcode-release-notes/xcode-27-release-notes), [27.2](https://developer.apple.com/documentation/xcode-release-notes/xcode-27_2-release-notes), macOS [27](https://developer.apple.com/documentation/macos-release-notes/macos-27-release-notes), [26](https://developer.apple.com/documentation/macos-release-notes/macos-26-release-notes), [26.4](https://developer.apple.com/documentation/macos-release-notes/macos-26_4-release-notes), [15](https://developer.apple.com/documentation/macos-release-notes/macos-15-release-notes), [AppKit 14](https://developer.apple.com/documentation/macos-release-notes/appkit-release-notes-for-macos-14), [Gatekeeper](https://developer.apple.com/news/?id=saqachfa).
- Windows: [Window](https://developer.apple.com/documentation/swiftui/window), [MenuBarExtra](https://developer.apple.com/documentation/swiftui/menubarextra), [Settings](https://developer.apple.com/documentation/swiftui/settings), [focusedSceneValue](https://developer.apple.com/documentation/swiftui/view/focusedscenevalue(_:_:)), [SceneStorage](https://developer.apple.com/documentation/swiftui/scenestorage), [activate()](https://developer.apple.com/documentation/appkit/nsapplication/activate()), [menus](https://developer.apple.com/design/human-interface-guidelines/menus), [menu bar](https://developer.apple.com/design/human-interface-guidelines/the-menu-bar), [WWDC24 windows](https://developer.apple.com/videos/play/wwdc2024/10148/), [menu bar settings](https://steipete.me/posts/2025/showing-settings-from-macos-menu-bar-items/).
- AppKit: [WWDC26 289](https://developer.apple.com/videos/play/wwdc2026/289/), [WWDC25 310](https://developer.apple.com/videos/play/wwdc2025/310/), [Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), [clipsToBounds](https://developer.apple.com/documentation/appkit/nsview/clipstobounds), [NSViewRepresentable](https://developer.apple.com/documentation/swiftui/nsviewrepresentable).
- Files: [sandbox access](https://developer.apple.com/documentation/security/accessing-files-from-the-macos-app-sandbox), [security scope](https://developer.apple.com/documentation/foundation/nsurl/startaccessingsecurityscopedresource()), [Hardened Runtime](https://developer.apple.com/documentation/security/hardened-runtime), [sandboxed helper](https://developer.apple.com/documentation/xcode/embedding-a-helper-tool-in-a-sandboxed-app), [keychains](https://developer.apple.com/documentation/technotes/tn3137-on-mac-keychains).
- Helpers: [SMAppService](https://developer.apple.com/documentation/servicemanagement/smappservice), [migration](https://developer.apple.com/documentation/servicemanagement/updating-helper-executables-from-earlier-versions-of-macos), [setCodeSigningRequirement](https://developer.apple.com/documentation/foundation/nsxpcconnection/setcodesigningrequirement(_:)), [XPCPeerRequirement](https://developer.apple.com/documentation/xpc/xpcpeerrequirement).
- Distribution: [signing](https://developer.apple.com/documentation/xcode/creating-distribution-signed-code-for-the-mac), [packaging](https://developer.apple.com/documentation/xcode/packaging-mac-software-for-distribution), [notarization](https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution), [notarytool](https://developer.apple.com/documentation/security/customizing-the-notarization-workflow), [updaters](https://developer.apple.com/documentation/security/updating-mac-software), [Sparkle](https://sparkle-project.org/documentation/), [Sparkle sandboxing](https://sparkle-project.org/documentation/sandboxing/), [xcodebuild](https://developer.apple.com/library/archive/technotes/tn2339/_index.html).
- Generated code: [SidebarCommands](https://developer.apple.com/documentation/swiftui/sidebarcommands), [ByteCountFormatter](https://developer.apple.com/documentation/foundation/bytecountformatter), [what to look for in review](https://google.github.io/eng-practices/review/reviewer/looking-for.html), [small changes](https://google.github.io/eng-practices/review/developer/small-cls.html), [NetNewsWire coding guidelines](https://github.com/Ranchero-Software/NetNewsWire/blob/main/Technotes/CodingGuidelines.md), [field report](https://www.indragie.com/blog/i-shipped-a-macos-app-built-entirely-by-claude-code), [macos-app-skills](https://github.com/fayazara/macos-app-skills).
