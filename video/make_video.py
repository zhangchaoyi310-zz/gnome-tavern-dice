#!/usr/bin/env python3
"""Generate frames for the Gnome Tavern Dice Hall demo video."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1280, 720
BG = (23, 16, 11)
CARD = (36, 26, 16)
GOLD = (232, 179, 75)
CREAM = (243, 229, 207)
MUTED = (201, 168, 106)
LINE = (74, 53, 32)

FD = "/usr/share/fonts/truetype/dejavu"
F_TITLE = ImageFont.truetype(f"{FD}/DejaVuSans-Bold.ttf", 72)
F_H2 = ImageFont.truetype(f"{FD}/DejaVuSans-Bold.ttf", 44)
F_BODY = ImageFont.truetype(f"{FD}/DejaVuSans.ttf", 30)
F_BODY_B = ImageFont.truetype(f"{FD}/DejaVuSans-Bold.ttf", 30)
F_MONO = ImageFont.truetype(f"{FD}/DejaVuSansMono.ttf", 23)
F_MONO_S = ImageFont.truetype(f"{FD}/DejaVuSansMono.ttf", 20)
F_SUB = ImageFont.truetype(f"{FD}/DejaVuSansMono-Oblique.ttf", 22)

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "frames")
os.makedirs(OUT, exist_ok=True)


def frame(idx, draw_fn, subtitle):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([24, 24, W - 24, H - 24], outline=LINE, width=2)
    draw_fn(d)
    # subtitle bar
    d.rectangle([0, H - 92, W, H], fill=(12, 8, 5))
    tw = d.textlength(subtitle, font=F_SUB)
    d.text(((W - tw) / 2, H - 66), subtitle, font=F_SUB, fill=CREAM)
    img.save(os.path.join(OUT, f"frame{idx}.png"))
    print("frame", idx)


def title_block(d, title, y=70):
    tw = d.textlength(title, font=F_H2)
    d.text(((W - tw) / 2, y), title, font=F_H2, fill=GOLD)


def body_lines(d, lines, x=110, y=190, gap=52, font=F_BODY, fill=CREAM):
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += gap
    return y


def mono_block(d, lines, x=90, y=170, gap=34):
    d.rectangle([70, y - 24, W - 70, y + gap * len(lines) + 16], fill=CARD)
    for ln in lines:
        d.text((x, y), ln, font=F_MONO, fill=CREAM)
        y += gap


# 1 — title
def f1(d):
    t = "GNOME TAVERN"
    tw = d.textlength(t, font=F_TITLE)
    d.text(((W - tw) / 2, 180), t, font=F_TITLE, fill=GOLD)
    t2 = "D I C E   H A L L"
    tw = d.textlength(t2, font=F_H2)
    d.text(((W - tw) / 2, 285), t2, font=F_H2, fill=CREAM)
    s = "A fully on-chain dice game on Gno.land"
    tw = d.textlength(s, font=F_BODY)
    d.text(((W - tw) / 2, 400), s, font=F_BODY, fill=MUTED)
    s2 = "Gnome Tavern Hackathon — Builder entry"
    tw = d.textlength(s2, font=F_BODY)
    d.text(((W - tw) / 2, 460), s2, font=F_BODY, fill=MUTED)


frame(1, f1, "Welcome to the Gnome Tavern Dice Hall — a fully on-chain dice game on Gno.land.")

# 2 — the game
def f2(d):
    title_block(d, "The game")
    body_lines(d, [
        "1.  Register your tavern name (one transaction)",
        "2.  Roll — two dice, seeded by the block height,",
        "      your address and the hall's roll counter",
        "3.  Scoring:  points = the sum of the dice",
        "      Doubles  ->  +10   (ale on the house)",
        "      7 or 11   ->  +15   (Dragon's Breath jackpot)",
        "4.  Titles: New Face -> Regular -> Dice Adept",
        "      -> High Roller -> Tavern Legend (500 pts)",
    ], y=170, gap=56)


frame(2, f2, "Register, roll two dice, climb the leaderboard. Doubles pay +10; 7 or 11 pays +15.")

# 3 — code
def f3(d):
    title_block(d, "One real Gno realm")
    mono_block(d, [
        "func Roll(cur realm) string {",
        "    caller := cur.Previous().Address()",
        "    p := patrons[caller]  // auto-register",
        "    seed := runtime.ChainHeight()*1000003",
        "          + int64(totalRolls)*7919",
        "          + int64(hashString(caller.String()))",
        "    d1, d2 := rollDie(seed, 1), rollDie(seed, 2)",
        "    // doubles +10 · 7 or 11 +15 · stats,",
        "    // leaderboard and recent-rolls feed",
        "}",
    ], y=185, gap=36)
    body_lines(d, ["Points only — the realm never custodies coins. Stdlib imports only."],
               x=110, y=560, font=F_BODY, fill=MUTED)


frame(3, f3, "Everything runs in one Gno realm: patrons, scoring, titles, leaderboard, live feed.")

# 4 — tests
def f4(d):
    title_block(d, "Tested before deployed")
    mono_block(d, [
        "$ gno lint .",
        "    (no issues)",
        "$ gno test .",
        "    ok      .    2.49s",
        "",
        "TestRegister          TestRollAutoRegisters",
        "TestLeaderboardOrder  TestTitles",
        "TestRollDieRange      TestRender",
    ], y=185, gap=38)


frame(4, f4, "Unit tests cover registration, ordering, titles, dice coverage and rendering. Lint is clean.")

# 5 — live local demo (real captured output)
def f5(d):
    title_block(d, "Running live (local devnet)")
    mono_block(d, [
        'Register("Barkeep Bram") ->',
        '  "Welcome to the Gnome Tavern, Barkeep',
        '   Bram! Your mug is on the shelf."',
        'Roll -> "rolled 3 + 1 = 4  +4 points"',
        'Roll -> "rolled 2 + 4 = 6  +6 points"',
        'Roll -> "rolled 1 + 5 = 6  +6 points"',
        "",
        "Leaderboard: 1 patron · 3 rolls",
        "#1 Barkeep Bram — 16 pts — New Face",
    ], y=180, gap=36)


frame(5, f5, "On a local devnet: Bram registers, rolls three times, and the hall page renders the board.")

# 6 — play on testnet
def f6(d):
    title_block(d, "Play it on the Onyx testnet")
    body_lines(d, [
        "Open the realm page on gnoweb -> Actions tab",
        "-> connect a wallet (Adena) -> Register -> Roll.",
        "",
        "Or read the hall with no wallet at all:",
    ], y=170, gap=52)
    mono_block(d, [
        "gnokey query vm/qrender \\",
        '  -data "gno.land/r/g1tpll...j5jc/taverndice:" \\',
        "  -remote https://rpc.onyx.testnets.gno.land:443",
    ], y=430, gap=36)


frame(6, f6, "On Onyx, anyone can play from the gnoweb Actions tab — or query the hall from a terminal.")

# 7 — closing
def f7(d):
    title_block(d, "Gnome Tavern — Dice Hall", y=120)
    body_lines(d, [
        "Realm:  gno.land/r/g1tpllcdzukkjyu7c9r2znfjvfzu6sdp4s59j5jc",
        "                  /taverndice   (Onyx testnet, chain onyx-1)",
        "Repo:   github.com/zhangchaoyi310-zz/gnome-tavern-dice",
        "Stack:  Gno v1.8.0 · gnoweb · zero external dependencies",
        "",
        "Small. Complete. On-chain.  —  MIT licensed",
    ], y=230, gap=56, font=F_MONO_S)


frame(7, f7, "Gnome Tavern Dice Hall — small, complete, and on-chain. Links are in the README. Thanks!")

print("done")
