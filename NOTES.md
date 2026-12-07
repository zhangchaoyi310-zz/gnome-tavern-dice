# Gnome Tavern Hackathon — NOTES

## Official requirements (from task brief; DoraHacks detail page fetch failed 2026-12-07, brief data used)
- Event: Gnome Tavern Hackathon (Gno.land), hosted on DoraHacks. Deadline: 2026-12-18 09:00 CST.
- Prizes: upfront $10,000 / 16 slots. 1st $2,000, 2nd $1,000, 14x Builder Award $500 each. Retention prizes exist but are NOT our target.
- Target: Builder Award ($500 x14) — bar = small but complete, really deployed, actually works.
- Submission requires: real deployment on testnet + deployment link, public code repo,
  genuine Gno components, README, demo video, project description.
- Scoring: Tech 40% / User traction 20% / Creativity 20% / Docs & demo 20%.
- Winner KYC: done by zz himself 2026-12-21..22 (NOT part of this task).

## Toolchain (verified from docs.gno.land getting-started, crawled 2026-12-07)
- Install: curl -fsSL https://raw.githubusercontent.com/gnolang/gno/master/misc/install.sh | sh -s -- --version v1.8.0
  (v1.8.0/v1.8.1 is what other live hackathon entries used). Binaries in $HOME/.gno/bin: gno, gnokey, gnodev.
- New API style: crossing functions take `cur realm` as first param; tests call fn(cross(cur));
  Render(path string) string returns Markdown for gnoweb.
- Local dev: `gnodev .` serves gnoweb at http://localhost:8888, keys auto-funded, chainid `dev`.

## Testnet (Onyx)
- chainid: onyx-1
- RPC: https://rpc.onyx.testnets.gno.land:443 (also https://rpc.latest.testnets.gno.land:443)
- Faucet: https://faucet.gno.land (pick current testnet/Onyx). NOTE: another entrant reported
  the Onyx faucet web form has an hCaptcha challenge -> if programmatic claim fails, funding
  becomes a human step (blocker to report, do not fake).
- Deploy namespace: gno.land/r/<own g1 address>/taverndice (address namespace needs no registration).
- Deploy: gnokey maketx addpkg -pkgpath ... -pkgdir . -gas-fee 5000ugnot -gas-wanted 5000000 -chainid onyx-1 -remote ...
- Storage deposit: 100 ugnot per byte of code+state; a ~15KB package locks ~1.5M ugnot (~1.5 GNOT). Faucet drips are 100+ GNOT, enough.
- Package approval: check https://gpas.latest.testnets.gno.land if a call fails right after deploy.
- Live page after deploy: https://onyx.testnets.gno.land/r/<addr>/taverndice (Content/Source/Actions tabs; Actions = interactive calls via Adena wallet or gnokey).

## Egress note
- This VM reaches the internet via an HTTP(S) proxy from env vars. Go's net/http honors
  HTTP_PROXY/HTTPS_PROXY, so gnokey should work; verify empirically with a query before deploy.

## Design (decided)
- Project: "Gnome Tavern Dice" — an on-chain tavern dice hall realm.
- Register a patron name; Roll two dice (block-height-seeded); points + doubles/jackpot bonuses;
  per-patron stats; global leaderboard (top 10) + recent-rolls feed rendered in gnoweb;
  patron titles by score. Points only — the realm never custodies coins (simple, safe, complete).
