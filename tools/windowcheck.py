"""Checks the look of the game's own windows for tools/check.py.

TF2 draws the console, the server browser, the options and the loading window with
resource/sourcescheme.res, and the advanced options and message windows with
resource/clientscheme.res. A blank edge or a wrong name breaks no file, so nothing
else notices it (mysthud#57). This fails when

  - an edge of a window, button, tab, field or menu is missing or can't be seen
  - a border is asked for by a name that no scheme file defines
  - the window in front looks like the windows behind it
  - a text, also in a selected row, can't be read on its background
"""
from __future__ import annotations

import os

SOURCE = "resource/sourcescheme.res"
CLIENT = "resource/clientscheme.res"
NOT_ON_WINDOWS = {"[$osx]", "[$linux]", "[$posix]", "[$x360]", "[!$win32]"}
SIDES = ("left", "right", "top", "bottom")

# Border names the windows ask for, and the sides that must show a line.
BORDERS = {
    "FrameBorder": SIDES, "ButtonBorder": SIDES, "ButtonDepressedBorder": SIDES,
    "ButtonKeyFocusBorder": SIDES, "ComboBoxBorder": SIDES, "MenuBorder": SIDES,
    "BaseBorder": SIDES, "BrowserBorder": SIDES, "PropertySheetBorder": SIDES,
    "DepressedButtonBorder": SIDES, "ScrollBarButtonBorder": SIDES,
    "TabBorder": ("left", "right", "top"), "TabActiveBorder": ("left", "right", "top"),
}
# (line or shape, what it lies on, smallest contrast)
SHAPES = [
    ("Border.DarkSolid", "Frame.BgColor", 2.0), ("Border.DarkSolid", "Frame.OutOfFocusBgColor", 2.0),
    ("Border.Bright", "Frame.BgColor", 2.5), ("Border.Bright", "TextEntry.BgColor", 3.0),
    ("Border.Dark", "Frame.BgColor", 2.5), ("Border.Dark", "ListPanel.BgColor", 3.0),
    ("CheckButton.Border1", "CheckButton.BgColor", 3.0), ("CheckButton.Border2", "CheckButton.BgColor", 3.0),
    ("Button.BgColor", "Frame.BgColor", 1.3), ("Button.BgColor", "TextEntry.BgColor", 1.5),
    ("Button.ArmedBgColor", "Button.BgColor", 1.5), ("Button.SelectedBgColor", "Button.BgColor", 1.3),
    ("ScrollBarSlider.FgColor", "ScrollBarSlider.BgColor", 3.0), ("Slider.NobColor", "Slider.TrackColor", 3.0),
    ("ProgressBar.FgColor", "ProgressBar.BgColor", 4.5), ("Frame.BgColor", "Frame.OutOfFocusBgColor", 1.2),
]
# (text, its background, smallest contrast)
TEXTS = [
    ("FrameTitleBar.TextColor", "Frame.BgColor", 4.5), ("FrameTitleBar.DisabledTextColor", "Frame.OutOfFocusBgColor", 4.5),
    ("Label.TextColor", "Frame.BgColor", 4.5), ("Label.DisabledFgColor1", "Frame.BgColor", 3.0),
    ("Button.TextColor", "Button.BgColor", 4.5), ("Button.ArmedTextColor", "Button.ArmedBgColor", 3.0),
    ("Button.DepressedTextColor", "Button.DepressedBgColor", 3.0), ("Button.SelectedTextColor", "Button.SelectedBgColor", 3.0),
    ("PropertySheet.TextColor", "Button.BgColor", 4.5), ("PropertySheet.SelectedTextColor", "Button.BgColor", 4.5),
    ("CheckButton.Check", "CheckButton.BgColor", 4.5),
    ("ListPanel.TextColor", "ListPanel.BgColor", 4.5), ("ListPanel.SelectedTextColor", "ListPanel.SelectedBgColor", 3.0),
    ("ListPanel.SelectedTextColor", "ListPanel.SelectedOutOfFocusBgColor", 3.0),
    ("SectionedListPanel.SelectedTextColor", "SectionedListPanel.SelectedBgColor", 3.0),
    ("TextEntry.TextColor", "TextEntry.BgColor", 4.5), ("TextEntry.DisabledTextColor", "Frame.BgColor", 3.0),
    ("TextEntry.SelectedTextColor", "TextEntry.SelectedBgColor", 3.0), ("RichText.TextColor", "RichText.BgColor", 4.5),
    ("RichText.SelectedTextColor", "RichText.SelectedBgColor", 3.0),
    ("Menu.TextColor", "Menu.BgColor", 4.5), ("Menu.ArmedTextColor", "Menu.ArmedBgColor", 3.0),
]
CLIENT_PAIRS = [
    ("Menu.TextColor", "Menu.BgColor", 4.5), ("Menu.ArmedTextColor", "Menu.ArmedBgColor", 3.0),
    ("TextEntry.SelectedTextColor", "TextEntry.SelectedBgColor", 3.0), ("Slider.NobColor", "Slider.TrackColor", 3.0),
    ("WindowButtonEdge", "DarkGrey", 3.0), ("TanLight", "WindowButton", 4.5), ("TanLight", "DarkCyan", 3.0),
]
DIALOGS = (
    "resource/ui/tfadvancedoptionsdialog.res", "resource/ui/mvmeconrequirementdialog.res",
    "resource/ui/econ/messageboxdialog.res", "resource/ui/econ/confirmdialog.res",
    "resource/ui/econ/confirmdialogabandonnopenalty.res", "resource/ui/econ/confirmdialogabandonpenalty.res",
    "resource/ui/econ/confirmdialogabandonsafe.res", "resource/ui/econ/confirmdialogoptout.res",
)


class Scheme:
    """A scheme file with its "#base" files, as the game merges them: the first value of a key counts."""

    def __init__(self, path: str, read) -> None:
        self.tree: dict = {}
        self._add(path, read, set())
        root = self.tree.get("scheme", {})
        self.colors, self.settings, self.borders = (root.get(k, {}) for k in ("colors", "basesettings", "borders"))

    def _add(self, path: str, read, seen: set[str]) -> None:
        if path in seen:
            return
        seen.add(path)
        nodes = read(path)
        self._merge(self.tree, nodes)
        for n in nodes:
            if n.key.lower() == "#base" and n.value:
                target = os.path.normpath(os.path.join(os.path.dirname(path), n.value.strip())).replace(os.sep, "/")
                if "#customizations" not in target:
                    self._add(target, read, seen)

    def _merge(self, into: dict, nodes) -> None:
        for n in nodes:
            key = n.key.lower()
            if key == "#base" or (n.cond or "").lower().replace(" ", "") in NOT_ON_WINDOWS:
                continue
            if n.children is None:
                into.setdefault(key, n.value)
            elif isinstance(into.setdefault(key, {}), dict):
                self._merge(into[key], n.children)

    def color(self, name: str) -> tuple[int, int, int, int] | None:
        """A colour by setting name, colour name or as numbers; None when nothing defines it."""
        for _ in range(8):
            parts = name.split()
            if len(parts) == 4 and all(p.isdigit() for p in parts):
                return tuple(int(p) for p in parts)
            name = self.colors.get(name.lower()) or self.settings.get(name.lower()) or ""
        return None

    def border(self, name: str) -> dict | None:
        """The block of a border; a name can stand for another name."""
        for _ in range(8):
            value = self.borders.get(name.lower())
            if value is None or isinstance(value, dict):
                return value
            name = value
        return None


def over(top, bottom) -> tuple[int, int, int, int]:
    a = top[3] / 255
    return (*(round(t * a + b * (1 - a)) for t, b in zip(top[:3], bottom[:3])), 255)


def light(c) -> float:
    lin = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in (x / 255 for x in c[:3])]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast(a, b) -> float:
    hi, lo = sorted((light(a), light(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def check_pairs(scheme: Scheme, path: str, pairs, ground, problems: list[str]) -> None:
    for top, bottom, least in pairs:
        a, b = scheme.color(top), scheme.color(bottom)
        if a is None or b is None:
            problems.append(f"{path}: {top if a is None else bottom} has no colour")
            continue
        b = over(b, ground)
        got = contrast(over(a, b), b)
        if got < least:
            problems.append(f"{path}: {top} on {bottom} has a contrast of {got:.1f}, at least {least} is needed")


def check_border(scheme: Scheme, path: str, name: str, sides, problems: list[str]) -> None:
    block = scheme.border(name)
    if block is None:
        problems.append(f"{path}: border {name} is not defined, the game draws none")
        return
    for side in sides:
        lines = [v for v in (block.get(side) or {}).values() if isinstance(v, dict)]
        colors = [scheme.color(line.get("color") or "") for line in lines]
        if not colors:
            problems.append(f"{path}: border {name} has no line on the {side}")
        elif any(c is None or c[3] < 128 for c in colors):
            problems.append(f"{path}: border {name} has an invisible line on the {side}")


def check(read, problems: list[str]) -> None:
    scheme = Scheme(SOURCE, read)
    for name, sides in BORDERS.items():
        check_border(scheme, SOURCE, name, sides, problems)
    if (scheme.border("FrameBorder") or {}).get("backgroundtype") == "2":
        problems.append(f"{SOURCE}: FrameBorder has round corners, its straight lines stick out of them")
    ground = scheme.color("Frame.BgColor") or (0, 0, 0, 255)
    check_pairs(scheme, SOURCE, SHAPES + TEXTS, ground, problems)

    client = Scheme(CLIENT, read)
    check_pairs(client, CLIENT, CLIENT_PAIRS, client.color("DarkGrey") or (0, 0, 0, 255), problems)
    for path in DIALOGS:
        root = next((n for n in read(path) if n.children is not None), None)
        window = next((n for n in (root.children if root else []) if n.children is not None), None)
        named = [n.value or "" for n in (window.children if window else []) if n.key.lower() == "border"]
        if not named:
            problems.append(f"{path}: the window has no border")
        for name in named + ["WindowButtonBorder"]:
            check_border(client, path, name, SIDES, problems)
