#!/bin/sh
# Lean 4.37.0-rc2 + prebuilt Mathlib in ~/leanml/gtc (about 11 GB, 10-15 minutes).
# The toolchain comes from releases.lean-lang.org: elan's own GitHub download is refused in the cloud container.
set -e
command -v lake >/dev/null || exit 0
V=4.37.0-rc2; REV=9f5e3ee2890d150b4b0cd169c90365256c03287b
mkdir -p ~/leanml/gtc ~/.elan/toolchains && cd ~/leanml
curl -fsSL -o lean.tar.zst https://releases.lean-lang.org/lean4/v$V/lean-$V-linux.tar.zst
pip install -q zstandard
python3 -c "import zstandard as z,tarfile as t;t.open(fileobj=z.ZstdDecompressor().stream_reader(open('lean.tar.zst','rb')),mode='r|').extractall('.')"
rm lean.tar.zst
ln -sfn ~/leanml/lean-$V-linux ~/.elan/toolchains/leanprover--lean4---v$V
cd gtc
M=https://github.com/leanprover-community/mathlib4
printf 'name = "gtc"\n[[require]]\nname = "mathlib"\ngit = "%s"\nrev = "%s"\n' $M $REV > lakefile.toml
echo "leanprover/lean4:v$V" > lean-toolchain
lake update
lake exe cache get
