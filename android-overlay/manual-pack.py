"""Assemble an Android bundle module from official AAPT2's proto-format APK.
Requires official Resources.proto / Configuration.proto generated Python bindings.
This is a fallback build when Gradle is unavailable; the result must be validated,
and the Play release must use a separate securely held upload key.
"""
import re, shutil, zipfile, argparse
from frameworks.base.tools.aapt2 import Resources_pb2
PACKAGE = "com.pabloprieto.stardusttolife"

def make_manifest(raw, debug, arm64_only=False):
    node = Resources_pb2.XmlNode.FromString(raw)
    root = node.element
    assert root.name == "manifest"
    package = PACKAGE + (".debug" if debug else "")
    a = next(a for a in root.attribute if a.name == "package")
    assert a.value == PACKAGE
    a.value = package
    uses = next(n.element for n in root.child if n.element.name == "uses-sdk")
    a = next(a for a in uses.attribute if a.name == "minSdkVersion")
    assert a.compiled_item.prim.int_decimal_value == 24
    a.compiled_item.prim.int_decimal_value = 26
    app = next(n.element for n in root.child if n.element.name == "application")
    ext = next(a for a in app.attribute if a.name == "extractNativeLibs")
    assert ext.compiled_item.prim.boolean_value
    ext.compiled_item.prim.boolean_value = debug and arm64_only
    if debug:
        label = next(a for a in app.attribute if a.name == "label")
        label.ClearField("compiled_item")
        label.value = "Stardust · Prueba"
    providers = {}
    for n in app.child:
        e = n.element
        if e.name != "provider":
            continue
        name = next(a.value for a in e.attribute if a.name == "name")
        authorities = next(a for a in e.attribute if a.name == "authorities")
        assert authorities.value == PACKAGE + ".fileprovider"
        suffix = {"androidx.core.content.FileProvider": ".fileprovider",
                  "androidx.startup.InitializationProvider": ".androidx-startup"}[name]
        authorities.value = package + suffix
        providers[name] = authorities.value
    assert len(providers) == 2 and len(set(providers.values())) == 2
    print("Manifest", package, providers)
    return node.SerializeToString()

p = argparse.ArgumentParser()
p.add_argument("proto_apk")
p.add_argument("module_zip")
p.add_argument("--debug", action="store_true")
p.add_argument("--arm64-only", action="store_true")
args = p.parse_args()
with zipfile.ZipFile(args.proto_apk) as z, zipfile.ZipFile(args.module_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=1, allowZip64=True) as w:
    for f in z.infolist():
        if f.is_dir():
            continue
        n = f.filename
        if args.arm64_only and n.startswith("lib/") and not n.startswith("lib/arm64-v8a/"):
            continue
        if n == "AndroidManifest.xml":
            w.writestr("manifest/AndroidManifest.xml", make_manifest(z.read(f), args.debug, args.arm64_only))
            continue
        elif re.fullmatch(r"classes\d*\.dex", n):
            dst = "dex/" + n
        elif n == "resources.pb" or n.startswith(("assets/", "lib/", "res/")):
            dst = n
        elif n.startswith("META-INF/") and n.upper().endswith((".RSA", ".DSA", ".SF", ".EC", "MANIFEST.MF")):
            continue
        else:
            dst = "root/" + n
        with z.open(f) as i, w.open(dst, "w", force_zip64=f.file_size > 2**31) as o:
            shutil.copyfileobj(i, o, 4 * 1024 * 1024)
