"""Layout and version checks for tools/check.py.

  - the HUD folder holds only HUD files, in the folders the game reads: layouts, schemes, fonts,
    materials and sounds.  No programs, scripts or libraries, nothing an anti-cheat could object to
  - file names work on Windows, Linux and Steam Deck alike
  - the panels at the top of the MvM screen stay below each other, with the same gap
  - the notification box stays at the bottom center, clear of the meters, the hints and the MvM rows
  - the MvM scoreboard has room for a full team, and streamer mode keeps its names off the screen
  - the version is one number: version.txt, info.vdf, the main menu label and the release record
"""
from __future__ import annotations

import json
import os
import re

# top-level folder -> file types that belong in it
ALLOWED = {
    "#customizations": {".res", ".txt"},
    "cfg": {".cfg", ".rc"},
    "materials": {".vmt", ".vtf"},
    "resource": {".res", ".txt", ".ttf", ".dat"},
    "scripts": {".res", ".txt", ".png"},
    "sound": {".mp3", ".wav", ".cache"},
}
# files at the top of the HUD folder that the release zip ships
SHIPPED_FILES = {"info.vdf", "version.txt"}
# files at the top that belong to the repository only
REPO_FILES = {
    "README.md", "CHANGELOG.md", "release-please-config.json", ".release-please-manifest.json",
    ".gitattributes", ".gitignore",
}
REQUIRED = (
    "info.vdf", "version.txt", "resource/clientscheme.res", "resource/ui/mainmenuoverride.res",
    "resource/ui/mainmenuoverride-version.res", "scripts/hudlayout.res",
)
# rayshud's own option variants: the source for tools/customizations.py, not read by the game
OPTION_SOURCES = "resource/ui/#customizations/"

UI_VERSION = "3"
SEMVER = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$")
BAD_CHARS = re.compile(r'[<>:"|?*\\\x00-\x1f]')
RESERVED = re.compile(r"^(con|prn|aux|nul|com[1-9]|lpt[1-9])(\..*)?$", re.I)
# Windows stops at 260 characters; the path of tf/custom/mysthud in a default Steam library takes about 80
MAX_PATH = 180


def shipped(path: str) -> bool:
    """True for a file the release zip holds."""
    top = path.split("/", 1)[0]
    if "/" not in path:
        return path in SHIPPED_FILES
    return top in ALLOWED and not path.lower().startswith(OPTION_SOURCES)


def check_layout(files: dict[str, str], collisions: list[tuple[str, str]], problems: list[str]) -> None:
    for a, b in collisions:
        problems.append(f"{a} and {b} differ only in upper and lower case: Windows keeps one of them")
    for path in sorted(files.values()):
        top, _, rest = path.partition("/")
        if not rest:
            if path not in SHIPPED_FILES | REPO_FILES:
                problems.append(f"{path}: not a HUD file, and not one of the repository's own files")
        elif top not in ALLOWED:
            problems.append(f"{path}: {top} is not a folder the game reads from a HUD")
        elif os.path.splitext(path)[1].lower() not in ALLOWED[top]:
            kinds = " ".join(sorted(ALLOWED[top]))
            problems.append(f"{path}: not a HUD file, {top} holds only {kinds}")
        for part in path.split("/"):
            if BAD_CHARS.search(part) or RESERVED.match(part) or part != part.strip() or part.endswith("."):
                problems.append(f"{path}: Windows cannot store the name {part!r}")
        if len(path) > MAX_PATH:
            problems.append(f"{path}: path is {len(path)} characters, over {MAX_PATH} it can break on Windows")
    for path in REQUIRED:
        if path not in files.values():
            problems.append(f"{path} is missing")


def value_at(nodes, *keys: str) -> str | None:
    """Value at a path of keys under the file's root block, keys in any case."""
    level = nodes[0].children if nodes and nodes[0].children is not None else []
    for i, key in enumerate(keys):
        node = next((n for n in level if n.key.lower() == key.lower()), None)
        if node is None:
            return None
        if i == len(keys) - 1:
            return node.value
        level = node.children or []
    return None


def check_version(root: str, files: dict[str, str], parse, problems: list[str]) -> None:
    """files: lower-case path -> real path.  parse(path) -> parsed nodes of a VDF file."""
    if "version.txt" not in files or "info.vdf" not in files:
        return  # reported as missing by check_layout
    with open(os.path.join(root, "version.txt"), encoding="utf-8") as fh:
        version = fh.read().strip()
    if not SEMVER.match(version):
        problems.append(f"version.txt: {version!r} is not a version like 1.2.3")
        return
    info = parse("info.vdf")
    if value_at(info, "ui_version") != UI_VERSION:
        problems.append(f'info.vdf: "ui_version" must be "{UI_VERSION}", or the game does not load the HUD')
    if value_at(info, "version") != version:
        problems.append(f'info.vdf: "version" is {value_at(info, "version")!r}, version.txt says {version}')
    label = "resource/ui/mainmenuoverride-version.res"
    if label in files:
        text = value_at(parse(label), "VersionLabel", "labelText")
        if text != "v" + version:
            problems.append(f"{label}: the main menu shows {text!r}, version.txt says {version}")
    record = os.path.join(root, ".release-please-manifest.json")
    if os.path.exists(record):
        try:
            with open(record, encoding="utf-8") as fh:
                released = json.load(fh).get(".")
        except (ValueError, AttributeError) as e:
            problems.append(f".release-please-manifest.json: does not parse ({e})")
            return
        if released is not None and released != version:
            problems.append(f".release-please-manifest.json: last release is {released}, version.txt says {version}")


GAP = (5, 6)  # units between the MvM rows (#53)
TANK_ROWS = 5  # the game shows up to five tank rows, one under the other


def check_mvm_stack(files: dict[str, str], parse, problems: list[str]) -> None:
    """Wave bar, robot row, boss bar, tank row: the same gap between them (#48, #53), the KOTH clocks above.

    The notification box ("Reviving Scout  40 / 75") stays away from them, in its place at the bottom center (#54).
    """
    ui = "resource/ui/"
    names = [ui + n + ".res" for n in (
        "hudobjectivekothtimepanel", "wavestatuspanel", "hudmannvsmachinestatus", "enemycountpanel", "hudbosshealth",
        "tankstatuspanel", "tankprogressbar", "huditemeffectmeter", "notifications/base_notification",
        "huditemeffectmeter_powerupbottle")]
    names.append("scripts/hudlayout-base.res")
    missing = [n for n in names if n not in files]
    if missing:
        problems.append(f"MvM top of the screen: {', '.join(missing)} missing")
        return
    koth, wave, status, count, boss, tank_box, tank, meter, note, bottle, layout = (parse(files[n]) for n in names)

    def num(nodes, *keys: str) -> int:
        """A height: "82" from the top of the screen, "c110" from its center, "r90" from its lower edge."""
        value = value_at(nodes, *keys)
        try:
            if value[:1] == "r":
                return 480 - int(value[1:])
            return 240 + int(value[1:]) if value[:1] == "c" else int(value)
        except (TypeError, ValueError):
            problems.append(f"MvM top of the screen: {'/'.join(keys)} is {value!r}, not a number")
            return 0

    def span(nodes, *panel: str) -> tuple[int, int]:
        top = num(nodes, *panel, "ypos")
        return top, top + num(nodes, *panel, "tall")

    clocks = [span(koth, *p) for p in (
        ("BlueTimer",), ("RedTimer",), ("BlueTimer", "if_match"), ("RedTimer", "if_match"), ("ActiveTimerBG",))]
    bars = [span(wave, p) for p in ("ProgressBar", "ProgressBarBG", "ProgressBarBG2")]
    wave_top, wave_end = min(a for a, _ in bars), max(b for _, b in bars)
    clock_end = max(b for _, b in clocks)
    if wave_top < clock_end:
        problems.append(f"MvM top of the screen: wave bar starts at {wave_top}, KOTH clocks end at {clock_end}")

    row = num(status, "WaveStatusPanel", "count_ypos")
    boss_top = num(layout, "HudBossHealth", "health_alive_pos_y") + num(boss, "HealthBarPanel", "ypos")
    tank_top = num(status, "BossStatusPanel", "ypos") + num(status, "BossStatusPanel", "yOffset")
    tank_tall = num(tank, "TankProgressBar", "tall")
    stack = [
        ("wave bar", wave_top, wave_end),
        ("robot row", row, row + num(count, "EnemyCountPanel", "tall")),
        ("boss bar", boss_top, boss_top + num(boss, "HealthBarPanel", "tall")),
        ("tank row", tank_top, tank_top + tank_tall),
    ]
    for (above, _, end), (below, start, _) in zip(stack, stack[1:]):
        if not GAP[0] <= start - end <= GAP[1]:
            problems.append(f"MvM top of the screen: {below} starts at {start}, {above} ends at {end}: "
                            f"the gap must be {GAP[0]} to {GAP[1]}")
    if num(layout, "HudBossHealth", "health_dead_pos_y") != num(layout, "HudBossHealth", "health_alive_pos_y"):
        problems.append("MvM top of the screen: the boss bar moves when the player is dead")
    if abs(num(tank_box, "Background", "xpos")) < 9999:
        problems.append("MvM top of the screen: the game's box behind the tank row must stay off the screen")
    # minimal HUD mode: the game puts the row 12 higher
    if num(status, "WaveStatusPanel", "count_ypos_minmode") - 12 != row:
        problems.append("MvM top of the screen: count_ypos_minmode must be count_ypos + 12")

    box, box_end = (num(layout, "NotificationPanel", "ypos") + y for y in span(note, "Notification_Background"))
    rows_end = tank_top + TANK_ROWS * tank_tall
    if box < rows_end:
        problems.append(f"notification box: starts at {box}, the MvM rows at the top end at {rows_end}")
    meter_end = span(meter, "HudItemEffectMeter")[1]
    if box < meter_end:
        problems.append(f"notification box: starts at {box}, the item meter above it ends at {meter_end}")
    # hints stand on the lower edge of their panel; the run clock of titan.tf has two lines, 12 each
    hint_end = span(layout, "HudHintDisplay")[1]
    hint = hint_end - 2 * num(layout, "HudHintDisplay", "text_ypos") - 2 * 12
    if box_end > hint:
        problems.append(f"notification box: ends at {box_end}, a hint of two lines starts at {hint}")
    # the MvM rows at the bottom: Credits, Missed, canteens (#58)
    bottle_top = num(bottle, "HudItemEffectMeter", "ypos")
    rows = [
        ("hint box", hint, hint_end), ("Credits row", *span(layout, "CurrencyStatusPanel")),
        ("Missed row", *span(status, "InWorldCurrencyPanel")),
        ("canteen row", bottle_top, bottle_top + num(bottle, "PowerupBG", "tall")),
        ("lower edge of the screen", 480, 480),
    ]
    for (above, _, end), (below, start, _) in zip(rows, rows[1:]):
        if start < end:
            problems.append(f"MvM bottom of the screen: {below} starts at {start}, {above} ends at {end}")


TEAM = 10  # defenders on a full MvM server: 32 slots, 22 of them robots
# screen height -> "tall" of the header font (DefaultVerySmall in clientscheme_fonts.res) at that height
HEADER_FONT = {720: 12, 768: 12, 900: 12, 1080: 14, 1200: 9, 1440: 9, 2160: 9}


def check_mvm_scoreboard(files: dict[str, str], parse, problems: list[str]) -> None:
    """Every player of a full team fits in the MvM player list (#55): the game switches its scrolling off."""
    board, scores, hide = ("resource/ui/mvmscoreboard-base.res", "resource/ui/scoreboard-base.res",
                           "streamermode/mvmscoreboard.res")
    hidden = [files[f] for f in files if f.startswith("#customizations/") and f.endswith(hide)]
    if board not in files or scores not in files or len(hidden) != 1:
        problems.append("MvM scoreboard: a layout file or the streamer mode file is missing")
        return
    nodes, stats = parse(files[board]), parse(files[scores])

    def num(source, *keys: str) -> int:
        value = value_at(source, *keys)
        try:
            return 240 + int(value[1:]) if value[:1] == "c" else int(value)
        except (TypeError, ValueError):
            problems.append(f"MvM scoreboard: {'/'.join(keys)} is {value!r}, not a number")
            return 0

    top, tall = num(nodes, "MvMPlayerList", "ypos"), num(nodes, "MvMPlayerList", "tall")
    row = num(nodes, "MvMPlayerList", "linespacing")
    for screen, font in HEADER_FONT.items():
        scale = screen / 480
        # the game starts 5 pixels down, and its header is the font and 7 pixels
        need = 5 + int(font * scale) + 7 + TEAM * int(row * scale)
        if need > int(tall * scale):
            problems.append(f"MvM scoreboard: {TEAM} players need {need} pixels at {screen}p, the list has {int(tall * scale)}")
    credits_end = (num(nodes, "CreditStatsContainer", "ypos") + num(nodes, "CreditStatsContainer", "CreditStatsBG", "ypos")
                   + num(nodes, "CreditStatsContainer", "CreditStatsBG", "tall"))
    name = num(nodes, "PopFileLabel", "ypos")
    name_end = name + num(nodes, "PopFileLabel", "tall")
    if name < credits_end or num(nodes, "PlayerListBG", "ypos") < name_end or top < name_end:
        problems.append(f"MvM scoreboard: the credits end at {credits_end}, the mission name is at {name} to {name_end}, "
                        f"the list starts at {top}: they must not overlap")
    # your own numbers stand below the list, with about 5 units of air above the digits
    own = sum(num(stats, *k) for k in (("BlueScoreBG", "ypos"), ("BlueScoreBG", "tall"), ("MainBG", "tall")))
    own -= num(stats, "LocalPlayerStatsPanel", "tall")
    if top + tall > own + 5:
        problems.append(f"MvM scoreboard: the list ends at {top + tall}, your own numbers start at {own + 5}")
    if num(parse(hidden[0]), "MvMPlayerList", "ypos") < 480:
        problems.append("MvM scoreboard: streamer mode must keep the list with the names off the screen")
