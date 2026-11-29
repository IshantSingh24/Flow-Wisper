import Foundation

enum DevBuild {
    static let label: String? = {
        if let stamp = Bundle.main.object(forInfoDictionaryKey: "FlowWisperDev") as? String { return stamp }
        return Bundle.main.bundleIdentifier == nil ? "swift run" : nil
    }()

    static var isDev: Bool { label != nil }

    static var supportFolder: String { isDev ? "FlowWisper Dev" : "FlowWisper" }

    static let channel = ProcessInfo.processInfo.environment["FLOWWISPER_DEBUG_CHANNEL"].flatMap { $0.isEmpty ? nil : $0 }
    static var debugChannel: String { "com.flowwisper.app.debug" + (channel.map { "." + $0 } ?? "") }

    static var logPath: String {
        let base = isDev ? "/tmp/flowwisper-dev-debug" : "/tmp/flowwisper-debug"
        return base + (channel.map { "-" + $0 } ?? "") + ".log"
    }
}
