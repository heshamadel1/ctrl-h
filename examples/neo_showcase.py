# Showcase video of the paper_yellow theme: every card style (22) and every block (48), one short scene each.
# Build:  CTRLH_THEME=paper_yellow python3 ../engine/build.py neo_showcase --vo silent.wav   (a silent WAV of DUR seconds is enough; sounds come from the SFX)
import copy, card_names
import docs_gallery_features as G
TK = {"t", "t0", "t1", "head_t", "press_t", "flip_t", "ex_t", "a_t", "t_like", "label_t", "t_end", "tc"}
def shift(x, off, key=None):
    if isinstance(x, dict): return {k: (v + off if k in TK and isinstance(v, (int, float)) and not isinstance(v, bool) else shift(v, off, k)) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        if x and all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in x) and key in ("press",): return [v + off for v in x]
        if len(x) >= 2 and isinstance(x[0], (int, float)) and not isinstance(x[0], bool) and isinstance(x[1], (str, int, float, list, tuple)) and key in ("pros", "cons", "stages", "badges", "pills", "txn", "hits"):
            return type(x)([x[0] + off] + [shift(v, off) for v in x[1:]])
        return type(x)(shift(v, off, key) for v in x)
    return x
def C(t): return [{"k": "card", "t": t, "text": "استخدم Cache للقراءة الكتير", "ok": True, "key": "Cache"}, {"k": "card", "t": t + .25, "text": "متخزنش الـ Password كنص", "ok": False}, {"k": "card", "t": t + .5, "text": "راجع الـ Logs كل يوم", "ok": None}]
SC = []; cur = 0.0
SC.append(dict(style="solid", t0=0, t1=5, stage=0, head="paper_yellow", head_t=.2, blocks=[{"k": "title", "t": .5, "text": "paper_yellow", "sub": "22 cards · 48 blocks"}])); cur = 5.0
for nm in card_names.ALL_NEW:
    SC.append(dict(style=nm, t0=cur, t1=cur + 3.6, stage=0, head="Card · " + nm, head_t=cur + .1, blocks=C(cur + .4))); cur += 3.6
for key in sorted(G.F):
    if key == "bars": continue
    title, blocks, ft, extra = G.F[key]; dur = max(ft + 1.4, 3.8)
    sc = dict(style="solid", t0=cur, t1=cur + dur, stage=1, head=title, head_t=cur + .1, blocks=shift(copy.deepcopy(blocks), cur)); sc.update(shift(copy.deepcopy(extra), cur)); SC.append(sc); cur += dur
DUR, T_END, TAG1, TAG2 = cur + 4, cur, cur + 1, cur + 2.5
STAGES = ["Cards", "Blocks"]; TECH = ["paper_yellow", "ctrl + h"]
KEYS = []; FLOW = []; HITS = []
