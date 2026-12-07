# 🍺 Gnome Tavern — Dice Hall

A fully on-chain tavern dice game on **Gno.land**, built for the **Gnome Tavern Hackathon** (DoraHacks).

Pull up a stool, register your tavern name, and roll the bone dice. Every roll is a real
transaction recorded on-chain forever: the realm keeps your score, your best roll, your
doubles and your jackpots — and ranks every patron on a public leaderboard.

> **Status: LIVE on the Onyx testnet** 🎉 —
> https://onyx.testnets.gno.land/r/g1tpllcdzukkjyu7c9r2znfjvfzu6sdp4s59j5jc/taverndice
> Deployed 2026-12-07 (addpkg tx `TSu8OrfRFJEseNXK3qVHZ23F4Q/J82XEMQA+wIw92eI=`, height 1685489)
> and seeded on-chain: 1 patron registered, 3 rolls played — see `evidence/testnet-qrender.txt`.

## 🎲 How to play

1. Open the realm page on gnoweb (link below once live) and go to the **Actions** tab —
   or use `gnokey maketx call` from a terminal.
2. Call **Register** with your tavern name (1–32 characters).
3. Call **Roll**. Two dice are thrown, seeded by the block height, your address and the
   hall's roll counter — deterministic on-chain, unpredictable before the block lands.
4. Scoring:
   - Base points = the sum of the two dice.
   - **Doubles** pour an ale on the house: **+10** (snake eyes included — the Gnome laughs, but pays).
   - A sum of **7 or 11** is the **Dragon's Breath** jackpot: **+15**.
5. Climb the titles: New Face → Tavern Regular (40) → Dice Adept (100) → High Roller (250) → **Tavern Legend** (500).

The realm is **points-only**: it never takes custody of coins, so playing is free apart
from testnet gas.

## 🔗 Deployment (Onyx testnet)

| | |
|---|---|
| Network | Onyx testnet, chain ID `onyx-1` |
| Realm path | `gno.land/r/g1tpllcdzukkjyu7c9r2znfjvfzu6sdp4s59j5jc/taverndice` |
| Deployer | `g1tpllcdzukkjyu7c9r2znfjvfzu6sdp4s59j5jc` (throwaway dev key, testnet only) |
| Realm page | https://onyx.testnets.gno.land/r/g1tpllcdzukkjyu7c9r2znfjvfzu6sdp4s59j5jc/taverndice |
| RPC | `https://rpc.onyx.testnets.gno.land:443` |
| Toolchain | Gno v1.8.0 |

Deploy it yourself (after funding the key from https://faucet.gno.land, network *Onyx*):

```sh
./deploy.sh
```

Or by hand:

```sh
export PATH="$HOME/.gno/bin:$PATH"
gnokey maketx addpkg \
  -pkgpath "gno.land/r/g1tpllcdzukkjyu7c9r2znfjvfzu6sdp4s59j5jc/taverndice" \
  -pkgdir realm \
  -gas-wanted 10000000 -gas-fee 1000000ugnot \
  -chainid onyx-1 -remote https://rpc.onyx.testnets.gno.land:443 \
  -broadcast tavern
```

Play from the terminal:

```sh
RPC=https://rpc.onyx.testnets.gno.land:443
PKG=gno.land/r/g1tpllcdzukkjyu7c9r2znfjvfzu6sdp4s59j5jc/taverndice
COMMON="-chainid onyx-1 -remote $RPC -gas-wanted 10000000 -gas-fee 1000000ugnot -broadcast"

gnokey maketx call $COMMON -func Register -args "Your Tavern Name" $PKG yourkey
gnokey maketx call $COMMON -func Roll $PKG yourkey

# Read the hall (no transaction needed):
gnokey query vm/qrender -data "$PKG:" -remote $RPC
```

## 🧱 What's inside

- `realm/taverndice.gno` — the game realm: patrons, scoring, titles, leaderboard ordering.
- `realm/render.gno` — the gnoweb views: the hall (intro + top-10 leaderboard + recent
  rolls), the full `leaderboard` page, and per-patron record cards at `patron/<address>`.
- `realm/taverndice_test.gno` — unit tests (registration, rename, auto-registration on
  first roll, leaderboard ordering, title thresholds, dice range/coverage, rendering).
- `demo/index.html` — a standalone demo page that reads the **live** leaderboard from
  the testnet RPC (`vm/qrender`) in your browser and links into gnoweb's Actions tab.
- `deploy.sh` — balance check → module-path switch → `addpkg` → on-chain verification
  (package files, a Register + Roll seeding, and a rendered-leaderboard capture).

### Design notes

- **Randomness:** dice are derived from `chain/runtime.ChainHeight()`, the caller's
  address hash and a global roll counter, mixed with a splitmix-style finalizer. The
  result is deterministic for a given transaction (as on-chain code must be) but cannot
  be known before the block is produced.
- **Leaderboard:** score desc, then fewest games, then name — computed with a small
  insertion sort; the hall is a tavern, not a stadium, so this stays cheap on-chain.
- **No external dependencies:** the realm imports only the Gno standard library
  (`chain/runtime`, `strconv`, `strings`), so it deploys anywhere the toolchain runs.

## 🧪 Run it locally

```sh
curl -fsSL https://raw.githubusercontent.com/gnolang/gno/master/misc/install.sh | sh -s -- --version v1.8.0
export PATH="$HOME/.gno/bin:$PATH"
# gno test needs a GNOROOT source tree:
curl -fsSL https://github.com/gnolang/gno/archive/refs/tags/v1.8.0.tar.gz | tar -xz
export GNOROOT=$PWD/gno-1.8.0

cd realm
gno lint .   # no issues
gno test .   # ok — 6 tests
gnodev .     # local chain + gnoweb at http://localhost:8888
```

Verified locally end-to-end: on a `gnodev` chain, `Register("Barkeep Bram")` plus three
`Roll` calls produce a live leaderboard and recent-rolls feed (see the demo video).

## 📜 License

MIT
