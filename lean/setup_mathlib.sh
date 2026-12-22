#!/bin/sh
# Lean 4.37.0-rc2 + prebuilt Mathlib in ~/leanml/gtc (about 11 GB, 10-15 minutes).
# The toolchain comes from releases.lean-lang.org: elan's own download (host release.lean-lang.org) is refused in the cloud container.
set -e
export PATH="$HOME/.elan/bin:$PATH"
if ! command -v lake >/dev/null; then   # install elan (gives lean and lake) from its GitHub release
  T=$(mktemp -d)
  curl -fsSL https://github.com/leanprover/elan/releases/latest/download/elan-x86_64-unknown-linux-gnu.tar.gz | tar xz -C "$T"
  "$T/elan-init" -y --default-toolchain none
fi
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
