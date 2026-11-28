// swift-tools-version: 6.0
import PackageDescription

let package = Package(
    name: "FlowWisper",
    platforms: [.macOS("14.4")],
    targets: [
        .executableTarget(name: "FlowWisper", path: "Sources/FlowWisper"),
        .executableTarget(name: "FlowWisperIcon", path: "Sources/FlowWisperIcon"),
        .testTarget(name: "FlowWisperTests", dependencies: ["FlowWisper"], path: "Tests/FlowWisperTests"),
    ],
    swiftLanguageModes: [.v5]
)
