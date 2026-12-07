# PROGRESS

## 2026-12-07
- [x] Read task brief; DoraHacks detail page fetch failed (upstream_fetch_failed) — proceeding on brief's official data, gap noted.
- [x] Verified toolchain/testnet facts from docs.gno.land (see NOTES.md).
- [x] Install Gno toolchain v1.8.0 (installer 403 on gnokey -> direct release download; GNOROOT = tools/gnoroot v1.8.0 source)
- [x] Write realm + tests, pass locally (gno lint OK, gno test ok — 6 tests)
- [x] Local gnodev run + interaction proof (Register + 3x Roll on local chain; qrender shows leaderboard + feed — evidence/local-calls.txt, evidence/local-qrender.txt)
- [x] Create key, fund from faucet, deploy to Onyx testnet — faucet funded 100,000,000 ugnot;
      addpkg landed: TX TSu8OrfRFJEseNXK3qVHZ23F4Q/J82XEMQA+wIw92eI=, HEIGHT 1685489
- [x] Verify live page + make real Roll calls on testnet — 2026-12-07: qfile lists the package,
      qrender renders the hall. Seeded: Register "Barkeep Bram" (TX BJ2Cwnj8NpAij7V+h36GeuFJVJ1Ak0zJoVdX/+fKIA4=, h 1685502)
      + 3 Rolls (h 1685504/1685505/1685506; scores 8, +22 Dragon's Breath, +22 Dragon's Breath -> 52 pts, Tavern Regular).
      Live render captured in evidence/testnet-qrender.txt (1 patron / 3 rolls / leaderboard).
      Note: deploy.sh step 5 originally failed with "pkgpath not specified" — this gnokey version
      requires the -pkgpath flag on maketx call (no positional pkgpath); deploy.sh fixed accordingly.
- [x] Public GitHub repo — https://github.com/zhangchaoyi310-zz/gnome-tavern-dice (created empty,
      pushed 2026-12-07 via GitHub connector snapshot push; main head d5ed48d574acaea22a9589e7b0b0af59e0e9cc16;
      17 text files: realm source, README, SUBMISSION, NOTES, PROGRESS, deploy.sh, demo/index.html,
      evidence txt x3, video/make_video.py + subs.srt, LICENSE, .gitignore.
      SKIPPED (connector is UTF-8 text only): video/gnome-tavern-dice-demo.mp4 (binary),
      video/frames/*.png (binary, gitignored), realm/gnomod.toml.bak + video/concat.txt (local intermediates))
- [ ] README + demo page + DoraHacks submission text pack
- [ ] Demo video (with audio track)
- [ ] DoraHacks submission (browser step — may be a blocker to hand back)
- [x] Deploy key created: tavern / g1tpllcdzukkjyu7c9r2znfjvfzu6sdp4s59j5jc (dev-only testnet key; mnemonic in keys/tavern-key-output.txt, 600, never committed)
- [!] 2026-12-07 ~16:2x CST: a network exec (gnokey RPC query + faucet probes) hit a user-approval card that TIMED OUT unapproved.
      Per instructions that call was NOT retried. Partial findings before the block: faucet.gno.land page loads an api.js + reCAPTCHA
      (web faucet likely needs a human captcha solve); onyx.testnets.gno.land/faucet returns 302.
      => Testnet funding/deploy path may need (a) approval for gnokey network calls and/or (b) a human faucet captcha step.
- [x] Public GitHub repo — PREPARED, not created: local git repo committed (main branch).
      gh CLI is not logged in and the GitHub connector cannot create repos (403) ->
      repo creation + push needs a browser task / gh login. Target: https://github.com/zhangchaoyi310-zz/gnome-tavern-dice
- [x] README + demo page + DoraHacks submission text pack (SUBMISSION.md)
- [x] Demo video: video/gnome-tavern-dice-demo.mp4 (63s, H.264 + AAC synth-pad audio track,
      burned-in subtitles + subs.srt; content = real code/tests/local-run evidence)
- [x] Deploy to Onyx testnet — DONE 2026-12-07 (see above). Live:
      https://onyx.testnets.gno.land/r/g1tpllcdzukkjyu7c9r2znfjvfzu6sdp4s59j5jc/taverndice
- [ ] DoraHacks submission — still needs a browser session logged in as zhangchaoyi310
      (deployment link is now live; demo video file is local-only, needs upload/hosting)

## BLOCKERS (2026-12-07) — RESOLVED except DoraHacks form
1. ~~Faucet funding needs a HUMAN~~ — resolved: balance 100,000,000 ugnot confirmed on-chain.
2. ~~gnokey network approval~~ — resolved: addpkg + seed calls broadcast successfully.
3. Remaining: DoraHacks submission form (browser login) and demo-video hosting — both are
   browser-side steps outside this deployment task.
