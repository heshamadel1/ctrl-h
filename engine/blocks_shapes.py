# Neo-brutalist blocks added in 3.1 (loaded by anim.py with exec, so it shares anim's globals).
#   keycaps, checklist, scorecard, tree, sequence, flipcard, cheatsheet, progress, glossary        (new)
#   proscons, tweet, roadmap, faq                                                                    (re-skins of compare / quote / timeline / poll)
# Look: ink border + hard black shadow on light themes, light border + accent shadow on dark ones; red = error, green = success, yellow (accent) = focus.
# Scene-file API: every block has "t" (appear time) and per-item "t".

_LT = bool(_T.get("light")); _ED = INK if _LT else PAPER; _SH = INK if _LT else lerp(BASEC, OR, .55); _TC = INK if _LT else PAPER
_GOK = (32, 180, 90); _BAD = (242, 53, 27); _MUTE = (120, 116, 106) if _LT else (150, 156, 170)
_FZ = 1.0 if WIDE else 1.15


def _sb(d, box, al, fill=None, r=10, off=9, bw=5):
    hard(d, box, fill or CARDC, _SH, border=_ED, a=al, r=r, off=off, bw=bw)


def _tt(d, x, y, text, size, col, al, anchor="mm", bold=True):
    txt(d, (x, y), text, size, A(col, al), anchor=anchor, bold=bold)


def _tick(d, cx, cy, s, col, al, w=7):
    d.line([(cx - s, cy), (cx - s * .35, cy + s * .7), (cx + s, cy - s * .7)], fill=A(col, al), width=w, joint="curve")


def _cross(d, cx, cy, s, col, al, w=7):
    d.line([(cx - s, cy - s), (cx + s, cy + s)], fill=A(col, al), width=w); d.line([(cx - s, cy + s), (cx + s, cy - s)], fill=A(col, al), width=w)


def _state_col(name, text=""):
    if name in ("green", "ok") or name is True: return _GOK
    if name in ("red", "err") or name is False: return _BAD
    if name == "yellow": return OR
    if name == "ink": return INK if _LT else PAPER
    dg = str(text)[:1]
    return _GOK if dg == "2" else OR if dg == "3" else _BAD if dg in ("4", "5") else (INK if _LT else PAPER)


# ------------------------------------------------------------------ keycaps
def draw_keycaps(d, box, b, t, k):
    """{t, keys:["Ctrl","H"], press:[t_key1, t_key2] (default: 0.6 s after t, then every 0.35 s), label:"Arabic caption", label_t}   each key sinks and turns yellow when pressed, then stays down"""
    x0, y0, x1, y1 = box; a0 = E(t, b["t"], .3)
    if a0 < .01: return
    keys = b["keys"]; n = len(keys); fs = 1.0 if WIDE else .85; kh = 150 * fs; fz = int(64 * fs)
    ws = [max(150 * fs, _tw(x_, fz) + 70 * fs) for x_ in keys]; gap = 70 * fs; total = sum(ws) + gap * (n - 1); x = (x0 + x1) / 2 - total / 2
    cy = (y0 + y1) / 2 - (34 if b.get("label") else 0) + (1 - a0) * 24; press = b.get("press") or [b["t"] + .6 + .35 * i for i in range(n)]
    for i, kk in enumerate(keys):
        w_ = ws[i]; yy = cy - kh / 2; sink = 14 * ss(prog(t, press[i], press[i] + .12)); down = t >= press[i]
        d.rounded_rectangle((x, yy + 20, x + w_, yy + kh + 20), 18, fill=A(_SH, a0))
        d.rounded_rectangle((x, yy + sink, x + w_, yy + kh + sink), 18, fill=A(OR if down else CARDC, a0), outline=A(_ED, a0), width=5)
        _tt(d, x + w_ / 2, yy + kh / 2 + sink, kk, fz, INK if (down or _LT) else PAPER, a0)
        if i < n - 1: _tt(d, x + w_ + gap / 2, cy + 8, "+", int(70 * fs), _TC, E(t, press[i + 1] - .15, .2) * a0)
        x += w_ + gap
    if b.get("label"):
        la = E(t, b.get("label_t", press[-1] + .25), .3); _tt(d, (x0 + x1) / 2, cy + kh / 2 + 78 + (1 - la) * 10, b["label"], int(40 * fs), _TC, la * a0)


# ------------------------------------------------------------------ checklist
def draw_checklist(d, box, b, t, k):
    """{t, items:[{t, text, ok: True|False|None}]}   a box per item; ok=True ticks green, ok=False crosses red, None stays empty (muted text)"""
    x0, y0, x1, y1 = box; S = b["items"]; n = len(S); gp = 16; h = min(96 * _FZ, (y1 - y0 - gp * (n - 1)) / max(1, n))
    for i, it in enumerate(S):
        al = E(t, it["t"], .3)
        if al < .01: continue
        ya = y0 + i * (h + gp) + (1 - al) * 20; _sb(d, (x0, ya, x1 - 10, ya + h), al, r=10, off=8, bw=4)
        ok = it.get("ok", True); q = ss(prog(t, it["t"] + .15, it["t"] + .5)); bx = x0 + 28; cy = ya + h / 2; r_ = h * .3
        d.rounded_rectangle((bx, cy - r_, bx + 2 * r_, cy + r_), 8, fill=A((_GOK if ok else _BAD) if ok is not None and q > .1 else CARDC, al), outline=A(_ED, al), width=4)
        if ok is True and q > .3: _tick(d, bx + r_, cy, r_ * .55 * q, (255, 255, 255), al, 6)
        if ok is False and q > .3: _cross(d, bx + r_, cy, r_ * .45 * q, (255, 255, 255), al, 6)
        fs_ = _fit(it["text"], int(36 * _FZ), x1 - x0 - 2 * r_ - 120, 18)
        if it["text"].isascii(): _tt(d, bx + 2 * r_ + 30, cy, it["text"], fs_, _TC if ok is not None else _MUTE, al, "lm")
        else: _tt(d, x1 - 40, cy, it["text"], fs_, _TC if ok is not None else _MUTE, al, "rm")


# ------------------------------------------------------------------ scorecard
def draw_scorecard(d, box, b, t, k):
    """{t, cards:[{t, from:"400ms", to:"40ms", label:"response", hot:False}]}   big before -> after numbers; hot:true = yellow card"""
    x0, y0, x1, y1 = box; C = b["cards"]; n = len(C); gp = 36; w = (x1 - x0 - 10 - gp * (n - 1)) / n; h = min(y1 - y0 - 12, 340 * _FZ)
    for i, c in enumerate(C):
        al = E(t, c["t"], .3)
        if al < .01: continue
        xa = x0 + i * (w + gp); ya = y0 + (1 - al) * 24; hot = c.get("hot"); _sb(d, (xa, ya, xa + w, ya + h), al, fill=OR if hot else None, r=10, off=10)
        tc = INK if (hot or _LT) else PAPER; cx = xa + w / 2; q = ss(prog(t, c["t"] + .3, c["t"] + .8)); fz = _fit(c["to"], int(64 * _FZ), w - 40, 22)
        _tt(d, cx, ya + h * .2, c["from"], _fit(c["from"], int(34 * _FZ), w - 40, 16), INK if hot else _MUTE, al); d.line([(cx - 22, ya + h * .38), (cx + 14, ya + h * .38)], fill=A(tc, al), width=6); d.polygon([(cx + 30, ya + h * .38), (cx + 12, ya + h * .38 - 12), (cx + 12, ya + h * .38 + 12)], fill=A(tc, al))
        _tt(d, cx, ya + h * .6, c["to"], int(fz * (.7 + .3 * q)), INK if hot else _GOK, al * q); _tt(d, cx, ya + h * .86, c["label"], _fit(c["label"], int(28 * _FZ), w - 30, 14), tc, al)


# ------------------------------------------------------------------ tree
def draw_tree(d, box, b, t, k):
    """{t, lines:[{t, text:"LoginController.php", depth:0, hl:False}]}   a folder tree on an ink panel; hl:true puts a yellow marker on the line"""
    x0, y0, x1, y1 = box; L = b["lines"]; n = len(L); a0 = E(t, b["t"], .3)
    if a0 < .01: return
    lh = min(52 * _FZ, (y1 - y0 - 60) / max(1, n)); fs = int(lh * .58); hard(d, (x0, y0, x1 - 10, y1 - 8), INK, _SH if not _LT else INK, border=INK if _LT else PAPER, a=a0, r=10, off=10, bw=5, dy=(1 - a0) * 20)
    for i, ln in enumerate(L):
        al = E(t, ln["t"], .25)
        if al < .01: continue
        yy = y0 + 36 + (i + .5) * lh; dep = ln.get("depth", 0); tx = x0 + 40 + dep * 46 * _FZ
        if ln.get("hl"):
            q = ss(prog(t, ln["t"] + .1, ln["t"] + .5)); d.rectangle((x0 + 22, yy - lh * .46, x0 + 22 + (x1 - x0 - 54) * q, yy + lh * .46), fill=A(OR, al))
        _tt(d, tx, yy, ("|- " if dep else "") + ln["text"], fs, INK if ln.get("hl") else (240, 236, 224), al, "lm")


# ------------------------------------------------------------------ sequence
def draw_sequence(d, box, b, t, k):
    """{t, actors:["Client","Server","DB"], msgs:[{t, from:0, to:1, text:"POST /login", back:False, err:False}]}   lifelines + arrows; back:true = dashed reply, err:true = red"""
    x0, y0, x1, y1 = box; A_ = b["actors"]; n = len(A_); M = b["msgs"]; a0 = E(t, b["t"], .3)
    if a0 < .01: return
    xs = [x0 + 110 + i * ((x1 - x0 - 220) / max(1, n - 1)) for i in range(n)]; ah = 60 * _FZ; step = min(96 * _FZ, (y1 - y0 - ah - 60) / max(1, len(M)))
    for i, nm in enumerate(A_):
        w_ = _tw(nm, int(28 * _FZ)) + 50; _sb(d, (xs[i] - w_ / 2, y0, xs[i] + w_ / 2, y0 + ah), a0, r=10, off=6, bw=4, ); _tt(d, xs[i], y0 + ah / 2, nm, int(28 * _FZ), _TC, a0)
        d.line([(xs[i], y0 + ah + 8), (xs[i], y0 + ah + 8 + (y1 - y0 - ah - 16) * a0)], fill=A(_ED, a0), width=4)
    for j, m in enumerate(M):
        al = E(t, m["t"], .25)
        if al < .01: continue
        ya = y0 + ah + 56 + j * step; xa, xb = xs[m["from"]], xs[m["to"]]; q = ss(prog(t, m["t"], m["t"] + .4)); xe = xa + (xb - xa) * q
        col = _BAD if m.get("err") else (_GOK if m.get("back") and m.get("ok") else _TC); sg = 1 if xb > xa else -1
        if m.get("back"):
            xx = xa
            while (xx - xe) * sg < -12: d.line([(xx, ya), (xx + sg * 12, ya)], fill=A(col, al), width=5); xx += sg * 22
        else: d.line([(xa, ya), (xe, ya)], fill=A(col, al), width=5)
        if q > .9: d.polygon([(xb, ya), (xb - sg * 20, ya - 12), (xb - sg * 20, ya + 12)], fill=A(col, al))
        _tt(d, (xa + xb) / 2, ya - 24, m["text"], _fit(m["text"], int(24 * _FZ), abs(xb - xa) - 20, 13), col if m.get("err") else _TC, al * q)


# ------------------------------------------------------------------ flipcard
def draw_flipcard(d, box, b, t, k):
    """{t, front:{tag:"MYTH", text, sub}, back:{tag:"FACT", text, sub}, flip_t}   the card turns around at flip_t (front is red-tagged, back is green-tagged and yellow)"""
    x0, y0, x1, y1 = box; a0 = E(t, b["t"], .3)
    if a0 < .01: return
    p = ss(prog(t, b["flip_t"], b["flip_t"] + .55)); face = b["back"] if p > .5 else b["front"]; sc = abs(math.cos(math.pi * p)); w = min(x1 - x0, 760 * _FZ) * (.08 + .92 * sc); h = min(y1 - y0 - 12, 340 * _FZ); cx = (x0 + x1) / 2; cy = (y0 + y1) / 2 + (1 - a0) * 22
    _sb(d, (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), a0, fill=OR if p > .5 else None, r=10, off=10)
    if sc < .55: return
    q = (sc - .55) / .45; tg = face.get("tag", "")
    if tg:
        tw = _tw(tg, int(26 * _FZ)) + 44; col = _GOK if p > .5 else _BAD; d.rounded_rectangle((cx - w / 2 + 30, cy - h / 2 + 26, cx - w / 2 + 30 + tw, cy - h / 2 + 26 + 46 * _FZ), 24, fill=A(col, a0 * q), outline=A(_ED, a0 * q), width=4); _tt(d, cx - w / 2 + 30 + tw / 2, cy - h / 2 + 26 + 23 * _FZ, tg, int(26 * _FZ), (255, 255, 255), a0 * q)
    tc = INK if (p > .5 or _LT) else PAPER; _tt(d, cx, cy + 6 - (24 if face.get("sub") else 0), face["text"], _fit(face["text"], int(56 * _FZ), w - 80, 22), tc, a0 * q)
    if face.get("sub"): _tt(d, cx, cy + h * .27, face["sub"], _fit(face["sub"], int(36 * _FZ), w - 80, 16), tc, a0 * q, bold=False)


# ------------------------------------------------------------------ cheatsheet
def draw_cheatsheet(d, box, b, t, k):
    """{t, rows:[{t, key:"401", text:"Unauthorized", color:"red"|"green"|"yellow"|"ink" (default: by the first digit: 2 green, 3 yellow, 4/5 red)}]}   key / value table"""
    x0, y0, x1, y1 = box; R_ = b["rows"]; n = len(R_); a0 = E(t, b["t"], .3)
    if a0 < .01: return
    rh = min(70 * _FZ, (y1 - y0 - 30) / max(1, n)); _sb(d, (x0, y0, x1 - 10, y0 + rh * n + 28), a0, r=10, off=10)
    for i, r in enumerate(R_):
        al = E(t, r["t"], .25)
        if al < .01: continue
        ya = y0 + 14 + i * rh
        if i % 2 == 0: d.rectangle((x0 + 6, ya, x1 - 16, ya + rh), fill=A(lerp(CARDC, _ED, .06), al))
        col = _state_col(r.get("color"), r["key"]); kw = max(100 * _FZ, _tw(r["key"], int(rh * .42)) + 40); d.rounded_rectangle((x0 + 30, ya + rh * .12, x0 + 30 + kw, ya + rh * .88), 8, fill=A(col, al), outline=A(_ED, al), width=3)
        _tt(d, x0 + 30 + kw / 2, ya + rh / 2, r["key"], int(rh * .42), INK if col == OR else (255, 255, 255), al); _tt(d, x0 + 60 + kw, ya + rh / 2, r["text"], _fit(r["text"], int(rh * .46), x1 - x0 - kw - 110, 16), _TC, al, "lm")


# ------------------------------------------------------------------ progress
def draw_progress(d, box, b, t, k):
    """{t, bars:[{t, label:"build", to:64, t1:(seconds to fill, default 0.9), color:"#hex" (default yellow, green at 100)}]}   labelled progress bars that fill up"""
    x0, y0, x1, y1 = box; B = b["bars"]; n = len(B); rh = min(84 * _FZ, (y1 - y0) / max(1, n)); lw = max(_tw(x_["label"], int(30 * _FZ)) for x_ in B) + 34
    for i, br in enumerate(B):
        al = E(t, br["t"], .25)
        if al < .01: continue
        yc = y0 + (i + .5) * rh + (1 - al) * 14; q = ss(prog(t, br["t"] + .15, br["t"] + .15 + br.get("t1", .9))); v = br["to"] * q
        _tt(d, x0 + 10, yc, br["label"], int(30 * _FZ), _TC, al, "lm"); bx0, bx1 = x0 + lw, x1 - 12; bh = rh * .34
        d.rounded_rectangle((bx0, yc - bh, bx1, yc + bh), 12, fill=A(CARDC, al), outline=A(_ED, al), width=5)
        col = _hex_rgb(br["color"]) if br.get("color") else (_GOK if br["to"] >= 100 and q > .98 else OR)
        if v > 1: d.rounded_rectangle((bx0 + 4, yc - bh + 4, bx0 + 4 + (bx1 - bx0 - 8) * v / 100, yc + bh - 4), 8, fill=A(col, al))
        _tt(d, bx1 - 22, yc, "%d%%" % round(v), int(bh * .9), INK if v > 92 and col != OR else (_TC if v < 90 else INK), al, "rm")


# ------------------------------------------------------------------ glossary
def draw_glossary(d, box, b, t, k):
    """{t, term:"Middleware", text:"Arabic meaning", example:"app.use(auth)" (optional, mono), ex_t}   one term with a yellow marker under it"""
    x0, y0, x1, y1 = box; a0 = E(t, b["t"], .3)
    if a0 < .01: return
    ex = b.get("example"); h = (270 if ex else 190) * (1 if WIDE else 1.1); cy0 = y0 + (1 - a0) * 20; _sb(d, (x0, cy0, x1 - 10, cy0 + h), a0, r=10, off=10)
    fs = _fit(b["term"], int(50 * _FZ), x1 - x0 - 120, 24); tw = _tw(b["term"], fs); q = ss(prog(t, b["t"] + .2, b["t"] + .7))
    d.rectangle((x0 + 36, cy0 + 28 + fs * .72, x0 + 36 + (tw + 10) * q, cy0 + 28 + fs * .72 + fs * .3), fill=A(OR, a0)); _tt(d, x0 + 40, cy0 + 28 + fs * .5, b["term"], fs, _TC, a0, "lm")
    _tt(d, x1 - 44, cy0 + 28 + fs + 44, b["text"], _fit(b["text"], int(36 * _FZ), x1 - x0 - 110, 18), _TC, a0 * E(t, b["t"] + .3, .3), "rm", bold=False)
    if ex:
        ea = E(t, b.get("ex_t", b["t"] + 1.0), .3); d.rounded_rectangle((x0 + 36, cy0 + h - 88, x1 - 46, cy0 + h - 24), 8, fill=A(INK, a0 * ea)); _tt(d, x0 + 62, cy0 + h - 56, ex, _fit(ex, int(30 * _FZ), x1 - x0 - 160, 14), (240, 236, 224), a0 * ea, "lm")


# ------------------------------------------------------------------ proscons
def draw_proscons(d, box, b, t, k):
    """{t, pros:[(t, text)], cons:[(t, text)], pros_title:"مميزات", cons_title:"عيوب"}   two columns with green ticks and red crosses (a re-skin of compare)"""
    x0, y0, x1, y1 = box; a0 = E(t, b["t"], .3)
    if a0 < .01: return
    gp = 40; w = (x1 - x0 - 10 - gp) / 2; cols = [(x0 + w + gp, b["pros"], b.get("pros_title", "مميزات"), _GOK, OR), (x0, b["cons"], b.get("cons_title", "عيوب"), _BAD, None)]
    for xa, its, tl, col, fl in cols:
        _sb(d, (xa, y0 + (1 - a0) * 20, xa + w, y1 - 14), a0, fill=fl, r=10, off=10); tc = INK if (fl or _LT) else PAPER
        _tt(d, xa + w / 2, y0 + 50, tl, int(44 * _FZ), tc, a0); d.line([(xa + 34, y0 + 92), (xa + w - 34, y0 + 92)], fill=A(INK if fl or _LT else PAPER, a0), width=4)
        n = max(1, len(its)); area = y1 - y0 - 130
        for j, (te, tx) in enumerate(its):
            ia = E(t, te, .3)
            if ia < .01: continue
            yy = y0 + 104 + area * (j + .5) / n; d.ellipse((xa + w - 78, yy - 22, xa + w - 34, yy + 22), fill=A(col, ia), outline=A(_ED, ia), width=3)
            (_tick if col == _GOK else _cross)(d, xa + w - 56, yy, 11 if col == _GOK else 9, (255, 255, 255), ia, 5); _tt(d, xa + w - 98, yy, tx, _fit(tx, int(38 * _FZ), w - 150, 16), tc, ia, "rm")


# ------------------------------------------------------------------ tweet
def draw_tweet(d, box, b, t, k):
    """{t, name:"Hesham", handle:"@ctrl_h", text:"Arabic or English", likes:"2.4K", reposts:"800", verified:True}   a post card (a re-skin of quote)"""
    x0, y0, x1, y1 = box; a0 = E(t, b["t"], .3)
    if a0 < .01: return
    h = min(y1 - y0 - 10, 330 * _FZ); ya = y0 + (1 - a0) * 22; _sb(d, (x0, ya, x1 - 10, ya + h), a0, r=14, off=10); r_ = 40 * _FZ
    d.ellipse((x0 + 34, ya + 30, x0 + 34 + 2 * r_, ya + 30 + 2 * r_), fill=A(INK if _LT else PAPER, a0)); _tt(d, x0 + 34 + r_, ya + 30 + r_, (b.get("name") or "?")[0].upper(), int(r_ * 1.1), OR if _LT else INK, a0)
    nx = x0 + 34 + 2 * r_ + 22; _tt(d, nx, ya + 30 + r_ * .55, b.get("name", ""), int(34 * _FZ), _TC, a0, "lm")
    if b.get("verified", True): vx = nx + _tw(b.get("name", ""), int(34 * _FZ)) + 36; d.ellipse((vx - 16, ya + 30 + r_ * .55 - 16, vx + 16, ya + 30 + r_ * .55 + 16), fill=A(OR, a0), outline=A(_ED, a0), width=3); _tick(d, vx, ya + 30 + r_ * .55, 8, INK, a0, 4)
    _tt(d, nx, ya + 30 + r_ * 1.45, b.get("handle", ""), int(26 * _FZ), _MUTE, a0, "lm", False)
    lines = wrap(b["text"], F(ARB, int(40 * _FZ)), x1 - x0 - 100) if not b["text"].isascii() else [b["text"]]
    for j, ln in enumerate(lines[:3]):
        yy = ya + 30 + 2 * r_ + 46 + j * 54 * _FZ
        if ln.isascii(): _tt(d, x0 + 44, yy, ln, int(40 * _FZ), _TC, a0, "lm")
        else: _tt(d, x1 - 50, yy, ln, int(40 * _FZ), _TC, a0, "rm")
    la = E(t, b.get("t_like", b["t"] + .8), .3); _tt(d, x0 + 44, ya + h - 40, "<3 " + str(b.get("likes", "")) + "    rt " + str(b.get("reposts", "")), int(26 * _FZ), _BAD if la > .5 else _MUTE, a0, "lm")


# ------------------------------------------------------------------ roadmap
def draw_roadmap(d, box, b, t, k):
    """{t, nodes:[{t, label, sub, state:"done"|"now"|"todo"}]}   a horizontal roadmap (a re-skin of timeline); 9:16 wraps to rows of 3"""
    x0, y0, x1, y1 = box; N = b["nodes"]; n = len(N); per = n if WIDE else 3; rows = -(-n // per); rowh = 250 * _FZ
    for i, nd in enumerate(N):
        row, ci = divmod(i, per); cnt = min(per, n - row * per); mg = 90 if WIDE else 150
        nd["_p"] = (x1 - mg - ci * ((x1 - x0 - 2 * mg) / max(1, cnt - 1)) if cnt > 1 else (x0 + x1) / 2, y0 + 70 + row * rowh)
    for i in range(n - 1):
        a, c = N[i], N[i + 1]; al = min(E(t, a["t"], .3), E(t, c["t"], .3))
        if al > .01 and abs(a["_p"][1] - c["_p"][1]) < 1: d.line([(a["_p"][0] - 44, a["_p"][1]), (c["_p"][0] + 44, c["_p"][1])], fill=A(_ED, al), width=8)
    for i, nd in enumerate(N):
        al = E(t, nd["t"], .3)
        if al < .01: continue
        cx, cy = nd["_p"]; st = nd.get("state", "todo"); r_ = 44 * _FZ * (1 + .08 * math.sin(math.pi * prog(t, nd["t"], nd["t"] + .5)))
        d.ellipse((cx - r_ + 8, cy - r_ + 8, cx + r_ + 8, cy + r_ + 8), fill=A(_SH, al)); d.ellipse((cx - r_, cy - r_, cx + r_, cy + r_), fill=A(_GOK if st == "done" else (OR if st == "now" else CARDC), al), outline=A(_ED, al), width=5)
        if st == "done": _tick(d, cx, cy, r_ * .42, (255, 255, 255), al, 7)
        else: _tt(d, cx, cy, str(i + 1), int(r_ * .8), INK if (st == "now" or _LT) else PAPER, al)
        _tt(d, cx, cy + r_ + 38, nd["label"], _fit(nd["label"], int(32 * _FZ), 230, 15), _TC, al)
        if nd.get("sub"): _tt(d, cx, cy + r_ + 76, nd["sub"], _fit(nd["sub"], int(24 * _FZ), 230, 13), _MUTE, al, bold=False)


# ------------------------------------------------------------------ faq
def draw_faq(d, box, b, t, k):
    """{t, items:[{t, q:"question", a:"answer", a_t}]}   questions that open to a yellow answer (a re-skin of poll)"""
    x0, y0, x1, y1 = box; S = b["items"]; n = len(S); slot = min(170 * _FZ, (y1 - y0) / max(1, n)); qh = slot * .42
    for i, it in enumerate(S):
        al = E(t, it["t"], .3)
        if al < .01: continue
        ya = y0 + i * slot + (1 - al) * 16; _sb(d, (x0, ya, x1 - 10, ya + qh), al, r=10, off=7, bw=4)
        d.rounded_rectangle((x0 + 22, ya + qh * .2, x0 + 22 + qh * .6, ya + qh * .8), 8, fill=A(OR, al), outline=A(_ED, al), width=3); _tt(d, x0 + 22 + qh * .3, ya + qh / 2, "?", int(qh * .5), INK, al)
        _tt(d, x1 - 40, ya + qh / 2, it["q"], _fit(it["q"], int(36 * _FZ), x1 - x0 - 160, 16), _TC, al, "rm" if not it["q"].isascii() else "rm")
        aa = E(t, it.get("a_t", it["t"] + 1.0), .3)
        if aa > .01:
            ay = ya + qh + 12 + (1 - aa) * 10; _sb(d, (x0 + 40, ay, x1 - 10, ay + slot * .4), aa, fill=OR, r=10, off=7, bw=4); _tt(d, x1 - 40, ay + slot * .2, it["a"], _fit(it["a"], int(34 * _FZ), x1 - x0 - 150, 16), INK, aa, "rm")


DRAW.update({"keycaps": draw_keycaps, "checklist": draw_checklist, "scorecard": draw_scorecard, "tree": draw_tree, "sequence": draw_sequence, "flipcard": draw_flipcard,
             "cheatsheet": draw_cheatsheet, "progress": draw_progress, "glossary": draw_glossary, "proscons": draw_proscons, "tweet": draw_tweet, "roadmap": draw_roadmap, "faq": draw_faq})
EXTRA_H.update({
    "keycaps": lambda b, w: int(300 if WIDE else 340),
    "checklist": lambda b, w: int(min(RY1 - RY0, len(b["items"]) * (96 * _FZ + 16))),
    "scorecard": lambda b, w: int(350 * _FZ),
    "tree": lambda b, w: int(min(RY1 - RY0, 70 + len(b["lines"]) * 52 * _FZ)),
    "sequence": lambda b, w: int(min(RY1 - RY0, 130 + len(b["msgs"]) * 96 * _FZ)),
    "flipcard": lambda b, w: int(370 * _FZ),
    "cheatsheet": lambda b, w: int(min(RY1 - RY0, 50 + len(b["rows"]) * 70 * _FZ)),
    "progress": lambda b, w: int(min(RY1 - RY0, len(b["bars"]) * 84 * _FZ)),
    "glossary": lambda b, w: int((290 if b.get("example") else 210) * (1 if WIDE else 1.1)),
    "proscons": lambda b, w: int(min(RY1 - RY0, 150 + max(len(b["pros"]), len(b["cons"])) * 84 * _FZ)),
    "tweet": lambda b, w: int(345 * _FZ),
    "roadmap": lambda b, w: int((200 if WIDE else 40 + 250 * (-(-len(b["nodes"]) // 3))) * (1 if WIDE else 1)),
    "faq": lambda b, w: int(min(RY1 - RY0, len(b["items"]) * 170 * _FZ)),
})
