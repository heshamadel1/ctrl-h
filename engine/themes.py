"""Colour themes: accent colour, card colour and background base colour (all RGB).
Pick one with CTRLH_THEME=<name> (or "theme" in ctrlh.config.json); CTRLH_ACCENT / CTRLH_CARD_COLOR / CTRLH_BG_COLOR still override single values."""
THEMES = {
    "orange": dict(accent=(255, 138, 17), card=(24, 26, 31), base=(13, 14, 16), note="orange on black (Ctrl + H original)"),
    "paper_orange": dict(accent=(255, 138, 17), card=(251, 248, 238), base=(242, 237, 224), light=True, bg="paper", note="LIGHT paper with an orange highlighter"),
    "paper_yellow": dict(accent=(255, 224, 0), card=(251, 248, 238), base=(242, 237, 224), light=True, bg="paper", card_style="solid", hard=True, note="LIGHT paper (same background as paper_orange); yellow cards with black bold text, thick ink border, hard shadow"),
    "soft_cream": dict(accent=(255, 138, 17), card=(255, 253, 249), base=(253, 247, 237), light=True, soft=True, bg="cream", note="SOFT cream: white rounded cards, light shadow, orange glow, dark logo"),
}
DEFAULT = "paper_orange"   # owner decision 2026-11-17; CTRLH_THEME / config "theme" still choose any theme
# `bg`: signature background style of a theme (used when config bg_style is the default hud_live; set "bg_style_locked": true to keep your own)
def hexs(c): return "#%02X%02X%02X" % tuple(c)
