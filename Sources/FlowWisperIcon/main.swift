import AppKit

let accent = NSColor(srgbRed: 0.91, green: 0.33, blue: 0.17, alpha: 1)
let darkBg = NSColor(srgbRed: 0x19 / 255.0, green: 0x19 / 255.0, blue: 0x19 / 255.0, alpha: 1)

enum FlowWisperLogo {
    static let dark = rgb(0x191919)
    static let mark = rgb(0xF6F6F6)
    static let bars: [CGRect] = [
        CGRect(x: 18, y: 18, width: 9, height: 64),
        CGRect(x: 31.75, y: 25, width: 9, height: 28),
        CGRect(x: 45.5, y: 29, width: 9, height: 42),
        CGRect(x: 59.25, y: 25, width: 9, height: 28),
        CGRect(x: 73, y: 18, width: 9, height: 64),
    ]

    static func rgb(_ hex: UInt32, _ alpha: CGFloat = 1) -> CGColor {
        CGColor(srgbRed: CGFloat(hex >> 16 & 0xFF) / 255, green: CGFloat(hex >> 8 & 0xFF) / 255,
                blue: CGFloat(hex & 0xFF) / 255, alpha: alpha)
    }

    static func drawIcon(_ c: CGContext, unit _: CGFloat) {
        c.saveGState()
        c.addPath(CGPath(roundedRect: CGRect(x: 0, y: 0, width: 100, height: 100), cornerWidth: 23, cornerHeight: 23, transform: nil))
        c.clip()
        c.setFillColor(dark)
        c.fill(CGRect(x: 0, y: 0, width: 100, height: 100))
        c.setFillColor(mark)
        for bar in bars {
            c.addPath(CGPath(roundedRect: bar, cornerWidth: 4.5, cornerHeight: 4.5, transform: nil))
        }
        c.fillPath()
        c.restoreGState()
    }
}

func render(_ px: Int, dev: Bool, ios: Bool = false) -> Data {
    let rep = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: px, pixelsHigh: px, bitsPerSample: 8,
                               samplesPerPixel: 4, hasAlpha: true, isPlanar: false, colorSpaceName: .deviceRGB,
                               bytesPerRow: 0, bitsPerPixel: 0)!
    NSGraphicsContext.saveGraphicsState()
    NSGraphicsContext.current = NSGraphicsContext(bitmapImageRep: rep)
    let s = CGFloat(px) / 1024
    let body = ios ? NSRect(x: -80 * s, y: -80 * s, width: 1184 * s, height: 1184 * s) : NSRect(x: 100 * s, y: 100 * s, width: 824 * s, height: 824 * s)
    let squircle = ios ? NSBezierPath(rect: NSRect(x: 0, y: 0, width: 1024 * s, height: 1024 * s))
        : NSBezierPath(roundedRect: body, xRadius: 185 * s, yRadius: 185 * s)
    if !ios {
        let shadow = NSShadow()
        shadow.shadowBlurRadius = 20 * s
        shadow.shadowOffset = NSSize(width: 0, height: -8 * s)
        shadow.shadowColor = NSColor.black.withAlphaComponent(0.25)
        shadow.set()
    }
    darkBg.setFill()
    squircle.fill()
    NSShadow().set()

    let c = NSGraphicsContext.current!.cgContext
    c.saveGState()
    c.translateBy(x: body.minX, y: body.maxY)
    c.scaleBy(x: body.width / 100, y: -body.height / 100)
    FlowWisperLogo.drawIcon(c, unit: body.width / 100)
    c.restoreGState()

    if dev {
        NSGraphicsContext.saveGraphicsState()
        squircle.addClip()
        accent.setFill()
        let band = ios ? NSRect(x: 0, y: 0, width: 1024 * s, height: 190 * s) : NSRect(x: body.minX, y: body.minY, width: body.width, height: 170 * s)
        band.fill()
        let font = NSFont.systemFont(ofSize: 110 * s, weight: .heavy)
        let text = NSAttributedString(string: "DEV", attributes: [
            .font: font, .foregroundColor: NSColor.white, .kern: 14 * s,
        ])
        let size = text.size()
        text.draw(at: NSPoint(x: band.midX - size.width / 2 + 7 * s, y: band.minY + (band.height - size.height) / 2 + 6 * s))
        NSGraphicsContext.restoreGraphicsState()
    }
    NSGraphicsContext.restoreGraphicsState()
    if ios, let image = rep.cgImage,
       let opaque = CGContext(data: nil, width: px, height: px, bitsPerComponent: 8, bytesPerRow: 0,
                              space: CGColorSpaceCreateDeviceRGB(), bitmapInfo: CGImageAlphaInfo.noneSkipLast.rawValue) {
        opaque.draw(image, in: CGRect(x: 0, y: 0, width: px, height: px))
        if let flat = opaque.makeImage() { return NSBitmapImageRep(cgImage: flat).representation(using: .png, properties: [:])! }
    }
    return rep.representation(using: .png, properties: [:])!
}

let args = Array(CommandLine.arguments.dropFirst())
let dev = args.contains("--dev")
if let i = args.firstIndex(of: "--ios"), i + 1 < args.count {
    try render(1024, dev: dev, ios: true).write(to: URL(fileURLWithPath: args[i + 1]))
    exit(0)
}
let out = URL(fileURLWithPath: args.first { $0 != "--dev" } ?? "AppIcon.iconset")
try FileManager.default.createDirectory(at: out, withIntermediateDirectories: true)
for size in [16, 32, 128, 256, 512] {
    try render(size, dev: dev).write(to: out.appendingPathComponent("icon_\(size)x\(size).png"))
    try render(size * 2, dev: dev).write(to: out.appendingPathComponent("icon_\(size)x\(size)@2x.png"))
}
