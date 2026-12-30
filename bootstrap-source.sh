#!/usr/bin/env bash
# Retrieve the complete source from this private repository. Requires authenticated gh CLI.
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
if [[ -f "$root/godot/project.godot" ]]; then echo "Source already restored"; exit 0; fi
repo="pabloprietorecio-afk/From-Stardust-to-Life"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
cd "$tmp"
gh release download source-bootstrap-0.1.1 --repo "$repo" --pattern stardust-source-0.1.1.zip
echo "09d65ddf11fde152f3f1d9daeb6c17d2374d92830f49beb98261707492715f1f  stardust-source-0.1.1.zip" | sha256sum -c
unzip -q stardust-source-0.1.1.zip -d source
test -f source/godot/project.godot
cp -a source/. "$root/"
cd "$root"
bash android-overlay/apply.sh
bash scripts/restore-media.sh
printf 'Verified native source restored under %s/godot\n' "$root"
printf 'No automatic commit, push or Google Play publishing performed.\n'
