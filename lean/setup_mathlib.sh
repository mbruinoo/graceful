#!/bin/sh
# Sets up Lean 4.37.0-rc2 + Mathlib (prebuilt) in ~/leanml/gtc. About 11 GB, 10-15 minutes.
# The toolchain comes from releases.lean-lang.org because elan's GitHub download is refused in the cloud container.
set -e
V=4.37.0-rc2; REV=9f5e3ee2890d150b4b0cd169c90365256c03287b
mkdir -p ~/leanml/gtc && cd ~/leanml
curl -sL -o lean.tar.zst https://releases.lean-lang.org/lean4/v$V/lean-$V-linux.tar.zst
pip install -q zstandard
python3 -c "import zstandard,tarfile;tarfile.open(fileobj=zstandard.ZstdDecompressor().stream_reader(open('lean.tar.zst','rb')),mode='r|').extractall('.')"
rm lean.tar.zst
mkdir -p ~/.elan/toolchains && ln -sfn ~/leanml/lean-$V-linux ~/.elan/toolchains/leanprover--lean4---v$V
cd gtc
printf 'name = "gtc"\n[[require]]\nname = "mathlib"\nscope = "leanprover-community"\ngit = "https://github.com/leanprover-community/mathlib4"\nrev = "%s"\n' $REV > lakefile.toml
echo "leanprover/lean4:v$V" > lean-toolchain
lake update || true
cp .lake/packages/mathlib/lean-toolchain ./lean-toolchain
lake exe cache get
echo "check a file with:  cd ~/leanml/gtc && lake env lean /path/to/File.lean"
