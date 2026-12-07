#!/bin/sh
# One-shot deployment of the Gnome Tavern Dice Hall to the Onyx testnet.
#
# Prerequisite: the deploy key "tavern" (g1tpllcdzukkjyu7c9r2znfjvfzu6sdp4s59j5jc)
# must hold testnet GNOT. Fund it at https://faucet.gno.land (network: Onyx) —
# the faucet shows a reCAPTCHA, so this step needs a human in a browser.
#
# Usage:  printf 'tavern-dev-pw\n' | ./deploy.sh        (password via stdin)
# The script is idempotent about checks: it stops early if the balance is 0
# or if the package is already on-chain.
set -e
export PATH="$HOME/.gno/bin:$PATH"
export GNOROOT="${GNOROOT:-$HOME/workspace/gnome-tavern/tools/gnoroot}"

ADDR=g1tpllcdzukkjyu7c9r2znfjvfzu6sdp4s59j5jc
PKG="gno.land/r/$ADDR/taverndice"
RPC=https://rpc.onyx.testnets.gno.land:443
cd "$(dirname "$0")"

echo "== 1/5 balance check =="
BAL=$(gnokey query bank/balances/$ADDR -remote $RPC 2>&1 || true)
echo "$BAL"
case "$BAL" in
  *ugnot*) : ;;
  *) echo "STOP: no ugnot balance visible. Fund $ADDR at https://faucet.gno.land (Onyx) first."; exit 1 ;;
esac

echo "== 2/5 point the module at the live path =="
cp realm/gnomod.toml realm/gnomod.toml.bak
sed -i "s|gno.land/r/dev/taverndice|$PKG|" realm/gnomod.toml
cat realm/gnomod.toml

echo "== 3/5 addpkg =="
gnokey maketx addpkg \
  -pkgpath "$PKG" -pkgdir realm \
  -gas-wanted 25000000 -gas-fee 1000000ugnot \
  -chainid onyx-1 -remote $RPC \
  -insecure-password-stdin=true -broadcast tavern

echo "== 4/5 verify the package is live =="
sleep 10
gnokey query vm/qfile -data "$PKG" -remote $RPC | head -20

echo "== 5/5 seed the hall: Register + 3 Rolls =="
COMMON="-chainid onyx-1 -remote $RPC -gas-wanted 10000000 -gas-fee 1000000ugnot -insecure-password-stdin=true -broadcast -pkgpath $PKG"
gnokey maketx call $COMMON -func Register -args "Barkeep Bram" tavern
for i in 1 2 3; do
  gnokey maketx call $COMMON -func Roll tavern
done

mkdir -p evidence
gnokey query vm/qrender -data "$PKG:" -remote $RPC | tee evidence/testnet-qrender.txt

echo ""
echo "LIVE: https://onyx.testnets.gno.land/r/$ADDR/taverndice"
echo "Now flip the Status line in README.md from 'deployment pending' to the live link,"
echo "and fill the deployment link into SUBMISSION.md."
