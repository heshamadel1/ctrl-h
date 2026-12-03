# 3.1 demo: the neo-brutalist cards and blocks in one short scene file (use with CTRLH_THEME=paper_yellow)
DUR, T_END, TAG1, TAG2 = 60.0, 56.0, 57.0, 58.5
STAGES = ["Neo"]; TECH = ["Demo"]
def card(t, text, ok=None, **k): return dict({"k": "card", "t": t, "text": text, "ok": ok}, **k)
SC = [
 dict(style="sticker", t0=0, t1=6, stage=0, head="Sticker", head_t=.1, blocks=[card(.5, "Cache بيقرّب الإجابة"), card(.9, "مش بتحسب كل مرة")]),
 dict(style="folder_tab", t0=6, t1=12, stage=0, head="Folder tab", head_t=6.1, blocks=[card(6.5, "verify the password", tag="auth.ts"), card(6.9, "issue a token", tag="jwt.ts")]),
 dict(style="stripe", t0=12, t1=18, stage=0, head="Status stripe", head_t=12.1, blocks=[card(12.5, "401 Unauthorized", False), card(12.9, "200 OK", True)]),
 dict(style="classic", t0=18, t1=24, stage=0, head="Keycaps", head_t=18.1, blocks=[{"k": "keycaps", "t": 18.5, "keys": ["Ctrl", "H"], "label": "اختصار الـ replace"}]),
 dict(style="classic", t0=24, t1=30, stage=0, head="Checklist", head_t=24.1, blocks=[{"k": "checklist", "t": 24.5, "items": [{"t": 24.8, "text": "validate input"}, {"t": 25.3, "text": "hash the password"}, {"t": 25.8, "text": "log failed attempts", "ok": False}]}]),
 dict(style="classic", t0=30, t1=36, stage=0, head="Flip card", head_t=30.1, blocks=[{"k": "flipcard", "t": 30.5, "flip_t": 32.5, "front": {"tag": "MYTH", "text": "الـ JWT مشفّر"}, "back": {"tag": "FACT", "text": "Base64 بس"}}]),
 dict(style="classic", t0=36, t1=42, stage=0, head="Roadmap", head_t=36.1, blocks=[{"k": "roadmap", "t": 36.5, "nodes": [{"t": 36.8, "label": "Design", "state": "done"}, {"t": 37.3, "label": "Build", "state": "now"}, {"t": 37.8, "label": "Ship"}]}]),
]
KEYS = []; FLOW = []; HITS = []
