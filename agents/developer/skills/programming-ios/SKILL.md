---
name: programming-ios
title: "iOS App Development: SwiftUI and UIKit"
description: "iOS app development with SwiftUI and UIKit: state and data flow, list identity, scenes and resizing, storage, purchases, performance and tests."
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

Use for iPhone and iPad work: SwiftUI, UIKit, life cycle, data, privacy, performance, tests and distribution. Keep the project's UI framework, persistence layer and architecture; fix state ownership, life-cycle behavior and platform integration inside them.

## Mental model

A view is SwiftUI's unit of invalidation: its body reruns when an input or a property it read changes, and its `init` reruns whenever the parent's body does. Identity (hierarchy position plus explicit ids) decides whether state survives. Life-cycle events arrive per scene, and a scene can resize at any moment. Keep three versions apart: build SDK, deployment target, running OS.

## Platform gate

As of 2026-12: Xcode 27.2 (27B52, 2026-10-29) with Swift 6.4 and the iOS 27.2 SDK; iOS and iPadOS 27.2.1 (2026-11-09); 27.3 is in beta. Xcode 27 needs an Apple silicon Mac with macOS 26.6 or later, deploys to iOS 15 through 27 and debugs on devices with iOS 17 or later. App Store uploads must be built with Xcode 26 or later and target iOS 13 or later; recheck before release.

- A newer Xcode or SDK does not authorize raising the deployment target, changing the Swift language mode or a build setting, or converting the project to the JSON `.xcproj` format (Xcode 27.2). Read `IPHONEOS_DEPLOYMENT_TARGET` from `xcodebuild -showBuildSettings` and write for it.
- Before using an API, read its availability on the Apple symbol page (DocC JSON `metadata.platforms` when the page needs JavaScript); compare it with the deployment target, not the host OS. Gate newer APIs with `#available` and keep a working path for older supported systems; add none for unsupported.
- Release-note items that start "In apps built with the iOS 27 SDK" take effect on moving to Xcode 27, with no code change.
- Report the scheme, configuration and destination that ran. A build with the new SDK is not a run on the oldest supported OS.

## What each version allows

- iOS 15: `task(id:)`, StoreKit `Transaction`. iOS 16: `NavigationStack`. iOS 18: `Tab`.
- iOS 17: `@Observable`, `@Bindable`, SwiftData, `containerRelativeFrame`; one-parameter `onChange(of:perform:)` and UIKit `traitCollectionDidChange` are deprecated.
- iOS 26: Liquid Glass (`glassEffect`), `safeAreaBar`, `BGContinuedProcessingTask`. `UIScreen.main`, `UIRequiresFullScreen` and `Text` concatenation with `+` are deprecated.
- Built with Xcode 27: `@State` is a macro that evaluates its initial value once, back to iOS 17. `alert` and `confirmationDialog` overloads that take an optional item or an error deploy to iOS 15.
- Built with the iOS 27 SDK: an app without the scene-based life cycle fails to launch; `Info.plist` needs a launch screen key; `TabView` can crash when its selection is a hidden tab; iPad apps resize continuously whatever orientations they declare; `canOpenURL` is deprecated (open the URL and handle failure); On Demand Resources are deprecated in favor of Background Assets.
- iOS 27: `AsyncImage` caches by HTTP headers; `MetricManager` replaces `MXMetricManager`.
- iOS 27.1 (Xcode 27.1 SDK): `ArrangementView`, reserved-region and hinge APIs for the folding iPhone Duo; zero default `UIView` layout margins. In Xcode 27.1 and 27.2 these APIs fail to compile for Mac Catalyst (known issue): guard them with `#if !targetEnvironment(macCatalyst)`.
- 27.3 beta: `NavigationView`, `foregroundColor`, `cornerRadius` and `tabItem` are marked deprecated.

## State and data flow

- Declare `@State` `private` with a value in one place. Built with Xcode 27, only a private `@State` defers its initial expression; otherwise the object is rebuilt on every parent update, as with Xcode 26. A value assigned in `init` is discarded when the declaration also has one, and may no longer compile.
- Store `@Observable` models in `@State`. An `ObservableObject` belongs in `@StateObject`, because `@State` ignores its published changes.
- Mark `@Observable` classes `@MainActor` unless the target sets main-actor default isolation. Make their property types `Equatable` so an equal assignment does not invalidate views.
- Pass a view the fields it reads, not the whole struct: SwiftUI compares value inputs field by field; any changed field reruns the body. A view that reads a model's whole array depends on every element.
- Split sections into `View` types with narrow inputs. A computed `some View` property shares the parent's invalidation, so it saves nothing. Keep view `init` to copying inputs: no decoding, file access or formatter creation.
- Do not write an `.if` modifier or branch the view to change one modifier: that replaces the view's identity, resetting its state. Put a ternary in the modifier argument.
- Keep each window's selection and navigation path in scene-root `@State` or `@SceneStorage`, not in `@AppStorage` or a singleton: two windows must navigate independently.

## Lists and identity

- Identify rows by a stable domain id. Do not use indices, `id: \.self` for data that reorders, or ids created inside `body`.
- Do not sort or filter in the `ForEach` argument, which reruns on every body evaluation; keep the derived collection on the model.
- Give each `List` row one top-level view. A top-level `switch` or `if`/`else` in the row makes SwiftUI evaluate every row's body to compute ids.

## UIKit, scenes and resizing

- Do not read `UIScreen.main`, `UIApplication.shared` or interface orientation for layout. Take scale and size from the nearest view's `traitCollection` or window scene; pass that context into helpers that lack it.
- Choose layouts from size classes, testing `== .regular`, not from device idiom or orientation: iPhone Duo is a phone with a compact-width outer display and a regular-width inner one. Keep selection and navigation state above any layout branch, so a resize does not reset it.
- `ArrangementView` pairs two views for flat and folded displays. Do not nest it in a scroll view, `NavigationSplitView` or grid, or put a `NavigationSplitView` or `TabView` inside it.
- Use system bars, `TabView` and toolbar items with a title and an icon; custom bars do not move to the iPhone Duo vertical bar. Pin them with `safeAreaInset` or `safeAreaBar`, not fixed padding.
- With Liquid Glass, remove custom backgrounds from bars and split views, and apply glass only to the most important custom controls. Test with Reduce Transparency and Reduce Motion.
- Size hit targets at 44x44 pt (HIG default; the minimum is 28x28 pt).

## Tasks, storage and purchases

- Start view-scoped async work with `.task(id:)`: SwiftUI cancels and restarts it when `id` changes. Check cancellation after each `await` before writing state.
- On iOS 26+, work a person starts goes in `BGContinuedProcessingTask`; transfers that must continue while suspended use a background URL session. Start it in the foreground from that action and report progress: when resources become constrained, the system first ends tasks showing little or no progress.
- SwiftData: the environment's context is bound to the main actor and saves implicitly. Pass `PersistentIdentifier` between actors, not model objects. A `@ModelActor` created on the main thread can run on it: create it from a `@concurrent` async function (Swift 6.2+).
- SwiftData with CloudKit: no unique attributes, every relationship optional, no `.deny` delete rule, and only additive schema changes after promotion to production.
- Surface save and migration failures. Do not recreate the store or substitute an in-memory container in production.
- StoreKit: iterate `Transaction.updates` from launch to catch unfinished transactions. Handle `.success`, `.pending` and `.userCancelled` separately, grant access only for `.verified`, remove it when `revocationDate` is set, call `finish()` after delivery.
- Treat deep links and restored routes as untrusted: validate them and re-check authentication before showing data.
- App Intents and widgets run without an app scene: reload durable state and re-check authorization.
- Privacy: offer in-app account deletion when the app creates accounts. Declare each required-reason API category in `PrivacyInfo.xcprivacy`; a third-party SDK needs its own manifest. Request a permission when the person uses the feature, not at launch, unless the app cannot work without it.

## Defaults of generated code to undo

Reviewers report these patterns in generated SwiftUI. In new code write the replacement when the target allows; in a fix or feature, keep the older API the edited code uses and offer the migration separately.

- Use `foregroundStyle`, `clipShape(.rect(cornerRadius:))`, `Tab` and `NavigationStack` with `navigationDestination(for:)` instead of `foregroundColor`, `cornerRadius`, `tabItem`, `NavigationView` and `NavigationLink(destination:)` in lists.
- Use `Button` instead of `onTapGesture` unless the tap location or count matters; give icon buttons text for VoiceOver: `Button("Add", systemImage: "plus", action: add)`.
- Use Dynamic Type text styles instead of `.font(.system(size:))`, and `containerRelativeFrame` or `visualEffect` instead of `GeometryReader` with fixed frames.
- Use `Text(value, format:)` instead of `String(format:)`; `Task.sleep(for:)` instead of `Task.sleep(nanoseconds:)`; do not patch an isolation error with `DispatchQueue.main.async`.
- Filter text the person typed with `localizedStandardContains`, not `contains`, a lowercased comparison or `localizedCaseInsensitiveContains`.
- Comment only what the code cannot say, such as a reason or a constraint. Do not add a comment that restates the line or view below it.
- Generated code invents APIs: confirm unfamiliar symbols on their documentation page.

## Performance and tests

- Measure one user-visible symptom (launch, hangs, hitches) in a release build on a device, before and after; simulator timing is no evidence. A hitch rate up to 10 ms/s is good; above 50 ms/s needs immediate attention.
- Profile with the Instruments SwiftUI template: it flags view bodies over 500 microseconds and shows what caused each update.
- UI tests that use XCUI APIs stay in XCTest, not Swift Testing. Xcode 27 adds `XCUIVoiceOverService` for VoiceOver checks and `runsForEachTargetApplicationUIConfiguration` to run a launch test in every supported orientation, localization and appearance.
- Test one journey from a fresh install and one after upgrading a populated store, on the minimum supported and current runtimes.

## Example

Search that cannot write a stale result (iOS 17+):

```swift
@MainActor @Observable final class SearchModel {
    var query = ""
    private(set) var results: [Item] = []

    func load(using search: (String) async -> [Item]) async {
        let found = await search(query)
        if !Task.isCancelled { results = found }   // a newer query cancels this task
    }
}

struct SearchScreen: View {
    @State private var model = SearchModel()   // private: built once with Xcode 27
    let search: (String) async -> [Item]

    var body: some View {
        List(model.results) { ItemRow(title: $0.title) }   // only the field the row reads
            .searchable(text: $model.query)
            .task(id: model.query) { await model.load(using: search) }
    }
}
```

## Checklist

- [ ] Every API exists at the deployment target or sits behind `#available`; the target and build settings are unchanged.
- [ ] `@State` is private and set in one place; rows have stable ids and narrow inputs.
- [ ] Layout follows size classes and keeps selection through a resize; no `UIScreen.main`.
- [ ] A cancelled or stale task cannot overwrite state; save and purchase failures reach the person.

## References

- [Apple release feed](https://developer.apple.com/news/releases/rss/releases.rss), [Xcode support matrix](https://developer.apple.com/support/xcode/), [upload requirements](https://developer.apple.com/news/upcoming-requirements/)
- iOS release notes: [27](https://developer.apple.com/documentation/ios-ipados-release-notes/ios-ipados-27-release-notes), [27.2](https://developer.apple.com/documentation/ios-ipados-release-notes/ios-ipados-27_2-release-notes), [26](https://developer.apple.com/documentation/ios-ipados-release-notes/ios-ipados-26-release-notes)
- Xcode release notes: [27](https://developer.apple.com/documentation/xcode-release-notes/xcode-27-release-notes), [27.1](https://developer.apple.com/documentation/xcode-release-notes/xcode-27_1-release-notes), [27.2](https://developer.apple.com/documentation/xcode-release-notes/xcode-27_2-release-notes)
- [SwiftUI updates](https://developer.apple.com/documentation/updates/swiftui), [State macro](https://developer.apple.com/documentation/swiftui/state()), [ArrangementView](https://developer.apple.com/documentation/swiftui/arrangementview)
- [Scene-based life cycle](https://developer.apple.com/documentation/uikit/transitioning-to-the-uikit-scene-based-life-cycle), [Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), [Designing for iPhone Duo](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo)
- Performance: [SwiftUI](https://developer.apple.com/documentation/xcode/understanding-and-improving-swiftui-performance), [hangs](https://developer.apple.com/documentation/xcode/understanding-hangs-in-your-app), [hitches](https://developer.apple.com/documentation/xcode/understanding-hitches-in-your-app), [launch](https://developer.apple.com/documentation/xcode/reducing-your-app-s-launch-time)
- SwiftData: [CloudKit](https://developer.apple.com/documentation/swiftdata/syncing-model-data-across-a-persons-devices), [ModelContext](https://developer.apple.com/documentation/swiftdata/modelcontext), [ModelActor](https://www.massicotte.org/model-actor/), [objects between contexts](https://www.hackingwithswift.com/quick-start/swiftdata/how-to-transfer-an-object-between-a-background-context-and-the-main-context)
- [Transaction.updates](https://developer.apple.com/documentation/storekit/transaction/updates), [PurchaseResult](https://developer.apple.com/documentation/storekit/product/purchaseresult), [long-running tasks](https://developer.apple.com/documentation/backgroundtasks/performing-long-running-tasks-on-ios-and-ipados)
- [Required reason API](https://developer.apple.com/documentation/bundleresources/describing-use-of-required-reason-api), [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/), HIG [accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility), [privacy](https://developer.apple.com/design/human-interface-guidelines/privacy)
- Xcode 27 agent skills, exported: [swiftui-specialist](https://github.com/artemnovichkov/xcode-skills), [test-modernizer](https://github.com/ChoiysApple/Xcode-27-Skills)
- Paul Hudson: [AI-generated Swift code](https://www.hackingwithswift.com/articles/281/what-to-fix-in-ai-generated-swift-code), [SwiftUI agent skill](https://github.com/twostraws/SwiftUI-Agent-Skill), [Swift rules](https://raw.githubusercontent.com/twostraws/SwiftUI-Agent-Skill/main/swiftui-pro/references/swift.md); Kodeco [Swift style guide](https://raw.githubusercontent.com/kodecocodes/swift-style-guide/main/README.markdown)
