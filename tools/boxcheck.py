"""Checks for tools/check.py that a text box has space around its text (mysthud#58).

A box that touches its text breaks no file, so nothing else notices it.  BOXES names every box of the HUD
that stands on a dark background with text in it, with the smallest space that looks right there.  Text that
is centered in its label gets the free part of the label's own height on top of that.  The place of the hint,
the notification strip and the MvM rows is checked in tools/layoutcheck.py.
"""
from __future__ import annotations

from layoutcheck import value_at

UI = "resource/ui/"
LAYOUT = "scripts/hudlayout-base.res"
TRAINING = UI + "hudtraining.res"
NOTES = UI + "notifications/"
VOTE = UI + "votehud-base.res"
ARENA = UI + "hudarenanotification.res"
PICKUP = UI + "econ/itempickuppanel.res"
WIN = UI + "winpanel-base.res"

# hint boxes the game draws itself: panel -> keys that hold the space, smallest value
DRAWN = {
    "HudHintDisplay": {"text_xpos": 4, "text_ypos": 4},
    "HudHintKeyDisplay": {"text_xpos": 4, "text_ypos": 4, "text_xgap": 4, "text_ygap": 4},
}
# file, box, texts in it, smallest space at the sides, smallest space above and below.
# A text that is a child of its box has its place from the box, all others from the same panel.
# "A/B" is box B inside panel A.
BOXES = [
    (TRAINING, "HudTrainingMsgBG", ("GoalLabel", "MsgLabel"), 9, 10),
    (VOTE, "VotePassed", ("PassedTitle", "PassedResult"), 10, 8),
    (VOTE, "VoteFailed", ("FailedTitle", "FailedReason"), 10, 8),
    (VOTE, "CallVoteFailed", ("FailedTitle", "FailedReason"), 10, 8),
    (VOTE, "VoteActive", ("Header", "Issue", "LabelOption1", "LabelOption2", "LabelOption3", "LabelOption4",
                          "LabelOption5", "VoteCountLabel"), 10, 5),
    (ARENA, "HudArenaNotificationBG", ("BalanceLabel", "BalanceLabelTip"), 10, 0),
    (UI + "hudalert.res", "HudAlertBG", ("AlertLabel",), 3, 3),
    (PICKUP, "DiscardButtonTooltip", ("TipLabel",), 8, 6),
    (WIN, "WinPanelBG2", ("AdvancingTeamLabel", "DetailsLabel", "Player1Score", "Player3Score",
                          "KillStreakPlayer1Score"), 10, 4),
] + [(UI + f, "TooltipPanel", ("TipLabel",), 10, 10) for f in (
    "craftingpanel.res", "matchmakingtooltip-base.res", "tfadvancedoptionsdialog.res",
    "econ/ducksleaderboardpanel.res", "econ/ducksleaderboards.res", "econ/questlogpanel.res")] + [
    (UI + "econ/questmappanel.res", "QuestMap/TooltipPanel", ("TipLabel",), 10, 10)]
# notification strips: the game sets the width and the space at the sides itself
STRIPS = ("base_notification", "notify_golden_wrench", "notify_how_to_control_ghost",
          "notify_how_to_control_kart", "notify_passtime_howto")
STRIP_SPACE = 3
AVATAR_GAP = 3  # a vote about a player: the game moves the text right by the avatar and this much


def check(files: dict[str, str], parse, problems: list[str]) -> None:
    """files: lower-case path -> real path.  parse(path) -> parsed nodes of a VDF file."""
    def num(path: str, *keys: str) -> int | None:
        value = value_at(parse(files[path]), *keys) if path in files else None
        try:
            return int(value)
        except (TypeError, ValueError):
            problems.append(f"{path}: {'/'.join(keys)} is {value!r}, not a number: is there space around the text?")
            return None

    def space(where: str, got: int | None, least: int) -> None:
        if got is not None and got < least:
            problems.append(f"{where}: {got} between the text and the edge of its box, {least} or more are needed")

    for panel, keys in DRAWN.items():
        for key, least in keys.items():
            space(f"{LAYOUT}: {panel} {key}", num(LAYOUT, panel, key), least)

    def inside(path: str, box: str, text: str, child: bool, side: int, height: int) -> None:
        level = box.split("/")
        at = (*level, text) if child else (*level[:-1], text)
        b = [num(path, *level, k) for k in ("wide", "tall")]
        b += [0, 0] if child else [num(path, *level, k) for k in ("xpos", "ypos")]
        t = [num(path, *at, k) for k in ("xpos", "ypos", "wide", "tall")]
        if None in b or None in t:
            return
        wide, tall, left, top = b
        x, y, w, h = t
        where = f"{path}: {text} in {box}"
        space(where + ", left", x - left, side)
        space(where + ", right", left + wide - x - w, side)
        space(where + ", above", y - top, height)
        space(where + ", below", top + tall - y - h, height)

    for path, box, texts, side, height in BOXES:
        if path not in files:
            problems.append(f"{path} is missing: its text box cannot be checked")
            continue
        for text in texts:
            # the tooltips grow with their text, by the game, from the place of the label
            child = value_at(parse(files[path]), *box.split("/"), text, "fieldName") is not None
            inside(path, box, text, child, side, height)
    for name in STRIPS:
        for text in ("Notification_Icon", "Notification_Label"):
            path = NOTES + name + ".res"
            top, tall, box = num(path, text, "ypos"), num(path, text, "tall"), num(path, "Notification_Background", "tall")
            if None not in (top, tall, box):
                space(f"{path}: {text}, above", top, STRIP_SPACE)
                space(f"{path}: {text}, below", box - top - tall, STRIP_SPACE)

    moved = [num(VOTE, "VoteActive", *k) for k in (
        ("wide",), ("Issue", "xpos"), ("Issue", "wide"), ("TargetAvatarImage", "wide"))]
    if None not in moved:
        wide, x, w, avatar = moved
        space(f"{VOTE}: Issue in VoteActive with an avatar, right", wide - x - avatar - AVATAR_GAP - w, 10)
    press = [num(TRAINING, "PressSpacebarToContinue", k) for k in ("ypos", "tall")]
    box = [num(TRAINING, "HudTrainingMsgBG", k) for k in ("ypos", "tall")]
    panel = num(TRAINING, "ObjectiveStatusTraining", "tall")
    if None not in press + box + [panel]:
        if press[0] < sum(box):
            problems.append(f"{TRAINING}: the \"press space\" strip starts at {press[0]}, the box above it ends at {sum(box)}")
        if max(sum(press), sum(box)) > panel:
            problems.append(f"{TRAINING}: the panel is {panel} high and cuts off the box that ends at {max(sum(press), sum(box))}")
