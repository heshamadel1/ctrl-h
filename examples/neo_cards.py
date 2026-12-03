# paper_yellow card showcase: only the card looks that are visibly different under this theme (the other six old styles look like these).
import os; os.environ["CTRLH_CARD_STYLES"] = "all"
import copy
KEEP = ["plain_dark", "tag_header", "solid_orange", "icon_box", "step_arrows", "soft_rounded",
        "sticker_tilted", "ticket_notch", "folder_tab", "stack_sheets", "corner_badge", "status_stripe", "browser_window", "speech_bubble", "marker_line", "folded_note"]
def C(t): return [{"k": "card", "t": t, "text": "استخدم Cache للقراءة الكتير", "ok": True}, {"k": "card", "t": t + .25, "text": "متخزنش الـ Password كنص", "ok": False}, {"k": "card", "t": t + .5, "text": "راجع الـ Logs كل يوم", "ok": None}]
SC = [dict(style="solid", t0=0, t1=5, stage=0, head="paper_yellow", head_t=.2, blocks=[{"k": "title", "t": .5, "text": "paper_yellow", "sub": "16 cards · 48 blocks"}])]; cur = 5.0
for nm in KEEP:
    SC.append(dict(style=nm, t0=cur, t1=cur + 3.8, stage=0, head="Card · " + nm, head_t=cur + .1, blocks=C(cur + .4))); cur += 3.8
DUR, T_END, TAG1, TAG2 = cur + 4, cur, cur + 1, cur + 2.5
STAGES = ["Cards"]; TECH = ["paper_yellow", "ctrl + h"]
KEYS = []; FLOW = []; HITS = []
