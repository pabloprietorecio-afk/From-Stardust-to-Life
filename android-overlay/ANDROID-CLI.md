# Android CLI fallback (no Gradle network)
The normal route is Godot's Gradle AAB export in CI. A separate local build uses the Android Developer documented precompiled module workflow with official Google Maven AAPT2 and bundletool. It creates an **unsigned** Play candidate, never uploads it, and does not change GitHub or Google Play billing.

1. Restore the initial archive with `bash bootstrap-source.sh`, and the Android overlay; restore and hash-check the large media.
2. Install Godot 4.8 and official Android 4.8-stable release template. Import the project. Make a temporary export preset identical to Android except `gradle_build/use_gradle_build=false`, format APK, blank min/target overrides (template API 24/36), minification off, `package/signed=false`. Export release APK and restore the original preset. Package is `com.pabloprieto.stardusttolife`.
3. Godot direct release APK exporter omits `res/mipmap-anydpi-v26/themed_icon.xml` while the resource table retains an entry. Restore that binary XML from the **matching official template APK** to the unsigned APK, if absent.
4. Obtain Google Maven AAPT2 `8.13.2-14304508`, Google bundletool `1.18.3`, and Android Open Source Project `frameworks/base/tools/aapt2/{Resources,Configuration}.proto`. Generate Python bindings with protoc using the source file path as imported (frameworks/base/tools/aapt2).
5. `aapt2 convert --output-format proto --enable-sparse-encoding -o proto.apk release-unsigned.apk`.
6. Use `manual-pack.py proto.apk base.zip` with the generated protobuf modules on PYTHONPATH. This adjusts the original direct export template minimum SDK from 24 to the planned 26; disables native extraction with 16KB page alignment; fixes Godot's duplicate provider authorities to the official template suffixes; and preserves resource table, all assets, libraries, DEX and non-signature Java metadata.
7. Save BundleConfig JSON:
```json
{"optimizations":{"uncompressNativeLibraries":{"enabled":true,"alignment":"PAGE_ALIGNMENT_16K"}},"compression":{"uncompressedGlob":["assets/**"]}}
```
Then `java -jar bundletool.jar build-bundle --modules=base.zip --config=bundle-config.json --output=candidate-unsigned.aab` and `java -jar bundletool.jar validate --bundle=candidate-unsigned.aab`.
Verify manifest (package, min/target, allowBackup false, separate provider authorities, no permissions), actual ELF segment alignment, archive integrity and SHA-256 for all seven OGV movies; inspect generated APKs with 16KB zipalign.

For a separate sideload-only test, `manual-pack.py proto.apk base-test.zip --debug` (optionally `--arm64-only`) uses package `com.pabloprieto.stardusttolife.debug`. For the compact ARM64-only test use a separate BundleConfig with uncompressNativeLibraries enabled=false; the manifest enables native library extraction while ELF LOAD segments retain 16KB alignment. Build a test AAB and create a universal APK set with bundletool using an ordinary **debug** key. This is not the Play upload key. No app can be promoted to Play production by this script.

Official guidance: https://developer.android.com/build/building-cmdline#bundletool-build
