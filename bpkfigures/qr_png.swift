// Write a QR code as a PNG, one pixel per module, with no quiet zone added beyond
// Core Image's own. Used by bpkfigures/qr_overlay.py (macOS only: Core Image).
//
//     swift qr_png.swift <text> <out.png> [L|M|Q|H]
import CoreImage
import Foundation
import ImageIO
import UniformTypeIdentifiers

let args = CommandLine.arguments
guard args.count >= 3 else { print("usage: qr_png.swift <text> <out.png> [L|M|Q|H]"); exit(2) }
let level = args.count > 3 ? args[3] : "M"
guard let filter = CIFilter(name: "CIQRCodeGenerator") else { print("no CIQRCodeGenerator"); exit(1) }
filter.setValue(args[1].data(using: .utf8), forKey: "inputMessage")
filter.setValue(level, forKey: "inputCorrectionLevel")
guard let img = filter.outputImage else { print("QR generation failed"); exit(1) }
let ctx = CIContext()
guard let cg = ctx.createCGImage(img, from: img.extent),
      let dest = CGImageDestinationCreateWithURL(URL(fileURLWithPath: args[2]) as CFURL,
                                                 UTType.png.identifier as CFString, 1, nil)
else { print("could not write \(args[2])"); exit(1) }
CGImageDestinationAddImage(dest, cg, nil)
guard CGImageDestinationFinalize(dest) else { print("could not write \(args[2])"); exit(1) }
print("\(Int(img.extent.width))x\(Int(img.extent.height)) modules")
