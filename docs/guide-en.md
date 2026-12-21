# First roll

[Home](../README_EN.md) · [中文](guide.md)

1. When a Windows build is available, verify its SHA-256 against the matching release checksum. Close any previous version and run the installer. Choose the installation folder and optional desktop shortcut. Open FilmCurve from Start. Uninstall via Settings → Apps → Installed apps. Previous builds and personal presets are retained.
2. Choose 设置 → 语言 / Language → English. Press Ctrl + O to open JPEG, PNG, 16-bit RGB TIFF or a supported NEF, ARW, CR2 or CR3 file. Camera model and compression can affect RAW support. An MPO JPEG opens at its primary frame.
3. Press Ctrl + M to preview base curves at the current EV. Select Compare, choose two to four stocks, then Side by side. Click a name to apply it.
4. Hold Backspace for the original. Space toggles Fit and 100%. Check texture at 100% with Ctrl + 1. Use Ctrl + H for history.
5. Export PNG for sharing or 16-bit RGB TIFF for further editing. TIFF omits alpha. A 33³ LUT captures color adjustments only.

Ctrl + Shift + O opens a folder. Left / Right navigates on the canvas. Ctrl + Shift + S overwrites the other edits on this roll after confirmation. Batch export applies the current settings uniformly.

Local recovery saves recent paths and settings. Press Ctrl + Shift + R before opening a new photo. Clear recovery data from Photos and history to pause autosave until restart. PNG and TIFF include software metadata. The optional product watermark is off by default.

[Report an issue](../CONTRIBUTING.md) · [Terms](../LICENSE.txt)

## Saturation

Adjust Saturation first, then use Vibrance for muted colors. Zero preserves the original look. At −100, disable halation and colored grain for neutral grayscale.

## NEF reference and selection

Choose Settings → RAW development preferences, then reopen the photo. Batch jobs use the same preferences. Automatic mode prefers as-shot WB with a daylight fallback. Suitable NEF color previews guide tone and saturation without replacing 16-bit RAW pixels. Only the dedicated Z8 decoder applies defringing. Standard mode uses daylight WB without either correction. Custom mode lets you choose each option and reports unavailable requested WB or NEF references.

Press Y for linked views, F11 for full screen and Esc to return. Customize shortcuts and panels in View. Ctrl + Shift + I imports multiple files. Ctrl-click or Shift-click within a filmstrip page to sync or export with the current settings.
