# DoraHacks submission pack — Gnome Tavern Hackathon

Fill the DoraHacks form with the fields below. Items marked ⏳ are filled in
after the testnet deployment lands (see deploy.sh).

## Project name
Gnome Tavern — Dice Hall

## Tagline / one-liner
A fully on-chain tavern dice game on Gno.land: register, roll the bone dice, and climb the leaderboard — every roll a real transaction, forever.

## Description (project intro)
The Gnome Tavern Dice Hall is a small but complete game realm on Gno.land.

Patrons register a tavern name and roll two dice. Points equal the sum of the dice;
doubles pour an ale on the house (+10, snake eyes included), and a sum of 7 or 11 is the
Dragon's Breath jackpot (+15). Dice are seeded by the block height, the caller's address
hash and a global roll counter, mixed with a splitmix-style finalizer — deterministic
on-chain, unpredictable before the block is produced.

The realm keeps per-patron stats (games, score, best roll, doubles, jackpots), a global
leaderboard with tavern titles (New Face → Tavern Regular → Dice Adept → High Roller →
Tavern Legend), and a recent-rolls feed. gnoweb renders it all: the hall page, a full
leaderboard page, and a record card per patron. Players interact through gnoweb's
Actions tab (Adena wallet) or gnokey — no custom frontend is required, and a standalone
demo page in the repo reads the live leaderboard straight from the testnet RPC.

The realm is points-only and never custodies coins. It imports nothing beyond the Gno
standard library, ships with unit tests (registration, rename, auto-registration,
leaderboard ordering, title thresholds, dice coverage, rendering — all passing), and was
verified end-to-end on a local devnet before testnet deployment.

## Tracks / category
Gaming / on-chain game (realm). Target prize: Builder Award.

## Tech stack
Gno (gno.land), toolchain v1.8.0 (gno / gnokey / gnodev), Onyx testnet (chain ID onyx-1), gnoweb.

## Links
- Code repository: https://github.com/zhangchaoyi310-zz/gnome-tavern-dice ✅ (public; source + docs + evidence pushed 2026-12-07; demo video mp4 is not in the repo — connector pushes text only, video needs separate hosting)
- Testnet deployment: https://onyx.testnets.gno.land/r/g1tpllcdzukkjyu7c9r2znfjvfzu6sdp4s59j5jc/taverndice ✅ LIVE (deployed 2026-12-07, addpkg tx TSu8OrfRFJEseNXK3qVHZ23F4Q/J82XEMQA+wIw92eI=; seeded with 1 patron + 3 rolls — evidence/testnet-qrender.txt)
- Realm path: gno.land/r/g1tpllcdzukkjyu7c9r2znfjvfzu6sdp4s59j5jc/taverndice
- Demo video: ⏳ (file: video/gnome-tavern-dice-demo.mp4 in the workspace; upload to the form / a video host)

## How to try it (for judges)
1. Open the testnet deployment link → Actions tab → connect Adena → Register("YourName") → Roll.
2. Or read the hall without any wallet: the deployment link's Content tab, or
   `gnokey query vm/qrender -data "gno.land/r/g1tpllcdzukkjyu7c9r2znfjvfzu6sdp4s59j5jc/taverndice:" -remote https://rpc.onyx.testnets.gno.land:443`.
3. Or run it locally in two minutes: clone the repo, `cd realm && gno test . && gnodev .`

## Team
Solo builder (zz / Zhang Chaoyi) with an AI engineering agent.
