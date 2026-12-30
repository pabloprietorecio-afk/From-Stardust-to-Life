#!/usr/bin/env bash
# Apply post-archive Android adaptive icon improvement.
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
test -f "$root/godot/project.godot"
cp "$root/android-overlay/icon-monochrome.svg" "$root/godot/branding/icon-monochrome.svg"
if ! grep -q '^launcher_icons/adaptive_monochrome_432x432=' "$root/godot/export_presets.cfg"; then
  sed -i '/adaptive_background_432x432/a launcher_icons/adaptive_monochrome_432x432="res://branding/icon-monochrome.svg"' "$root/godot/export_presets.cfg"
fi
