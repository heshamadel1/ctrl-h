# Catalog: everything the kit can do, with a name and a code
One reference for anyone using the skill. Pick from it by NAME (or code) when you ask Claude for a video: "theme paper_orange, only cards A03 and A06, background H2".

## How to use it (30 seconds)
1. Send Claude your script (and your voiceover WAV).
2. Claude asks ONE question: **theme** (`orange`, `paper_orange` or `soft_cream`), **size** (16:9 or 9:16), **captions** (optional), **cards** (all types, ONE card look, or certain families A-H), **background**, **sounds** (by name or automatic) and **thumbnail** (optional).
3. Claude builds: lint, contact sheet, render (long videos split into parts of at most 180 s), SFX, mux, `meta.md`, `chapters.txt`.
4. You get the video, its thumbnail and a short list of the features used. Changes: say what to change; only the touched scenes re-render.

Own scene files: Python or JSON (`engine/scenefile.py`), or JavaScript with `node/ctrlh.js`.
Turn blocks off: `"disabled_blocks": "poll,predict"`. One basic card look for the whole video: `"card_style": "glass_blur"`.
Pictures are contact sheets in `docs/images/` (names written under each picture).

## A. Basic cards (the `card` block, 12 looks)
Picture: `cards-dark.png / cards-paper.png`

| code | name | use for |
|---|---|---|
| A01 | `plain_dark` | good/bad statements |
| A02 | `tag_header` | rules, definitions |
| A03 | `glass_blur` | calm explanations |
| A04 | `numbered_list` | steps, mistakes |
| A05 | `outline_thin` | calm lines |
| A06 | `solid_orange` | one key statement |
| A07 | `neon_glow` | emphasis |
| A08 | `paper_note` | high contrast |
| A09 | `soft_rounded` | right/wrong lists |
| A10 | `terminal_window` | commands, results |
| A11 | `step_arrows` | ordered steps |
| A12 | `icon_box` | right/wrong lists |
| A13 | `sticker_tilted` | one fact that must stand out (yellow, slightly tilted) |
| A14 | `ticket_notch` | numbered steps (notches + stub number) |
| A15 | `folder_tab` | file names / code topics (yellow tab with `tag`) |
| A16 | `stack_sheets` | layers, groups (`hot: true` = yellow top sheet) |
| A17 | `corner_badge` | ordered lists (black number badge) |
| A18 | `status_stripe` | errors / success (red / green side stripe from `ok`) |
| A19 | `browser_window` | UI, pages (title bar with three dots) |
| A20 | `speech_bubble` | quotes, what someone says |
| A21 | `marker_line` | key sentences (no box, yellow highlighter) |
| A22 | `folded_note` | notes, tips (folded corner) |

## B. Infographic cards
Picture: `blocks-sheet-1.png`

| code | name | use for |
|---|---|---|
| B01 | `icards` | icon cards for list topics |
| B02 | `steplist` | steps with file + lines |
| B03 | `fixcards` | problem chain then fix |
| B04 | `icon3d` | 3D icon row |

## C. Compare cards
Picture: `blocks-sheet-1.png / blocks-sheet-2.png`

| code | name | use for |
|---|---|---|
| C01 | `versus` | side by side with code and bullets |
| C02 | `matrix` | feature table |
| C03 | `tabcard` | tabs (play / rec / edit) |
| C04 | `compare` | two panels |
| C05 | `titlevs` | vs header |
| C06 | `split` | two systems split screen |

## D. Technical cards
Picture: `blocks-sheet-1.png`

| code | name | use for |
|---|---|---|
| D01 | `arch` | architecture nodes + request dots |
| D02 | `er` | database tables + FK lines |
| D03 | `http-diff` | HTTP request/response and code diff |
| D04 | `queue` | worker + queue jobs |
| D05 | `recap` | summary card |

## E. Flow and system cards
Picture: `blocks-sheet-1.png / blocks-sheet-2.png`

| code | name | use for |
|---|---|---|
| E01 | `chain` | chain of handlers |
| E02 | `pipeline` | pipeline stages |
| E03 | `deviceflow` | device to server flow |
| E04 | `flow / flowmini` | nodes + steps |
| E05 | `hub` | hub and spokes |
| E06 | `timeline` | timeline nodes |
| E07 | `grid-tiles` | tiles grid |
| E08 | `sysdiagram` | ONE stateful system diagram that changes in stages with no cut (nodes, DB tables, transactions, envelopes, stickers); works on the 3 themes; demo `examples/sysdiagram_demo_scenes.py` |

Parts of `sysdiagram` (named, reusable looks):

| name | what it is |
|---|---|
| `sd_node` | node card: icon + name, outline colour = state (idle / ok / err / hot / ghost), pulse ring on change |
| `sd_badge` | corner badge: ok / err / ghost / lock |
| `sd_pill` | status pill under a node: filled, `:outline` or `:dim` |
| `sd_table_group` | DB box with a `DB` tab and two tables (orders / outbox), row chips with `placed / new / sent` |
| `sd_lock_select` | dashed selection around a row + lock badge, check when the transaction ends |
| `sd_txn_pill` | BEGIN (grey) / COMMIT (green) / ROLLBACK (red) beside a node |
| `sd_envelope` | purple envelope that travels along a right-angle path (red with X when it is lost) |
| `sd_ledger` | ✓ strip of chips (#41 #42 ...) = idempotency inbox |
| `sd_sticker` | tilted result sticker ("Out of sync", "All or nothing") |
| `sd_stage_pill` | pill above the panel ("3/5 OUTBOX TABLE"), swaps with a pop |
| E08 | `sysdiagram` | stateful system diagram that changes over stages with no cut (Transactional Outbox, retries, sagas, CQRS…) |

## F. Code cards
Picture: `blocks-sheet-1.png / blocks-sheet-2.png`

| code | name | use for |
|---|---|---|
| F01 | `code-focus` | code with line focus |
| F02 | `code-terminal` | terminal look |
| F03 | `codeann` | code with annotations |

## G. Interactive cards
Picture: `blocks-sheet-1.png / blocks-sheet-2.png / blocks-sheet-3.png`

| code | name | use for |
|---|---|---|
| G01 | `shock` | 3 s hook |
| G02 | `strike` | wrong struck, right shown |
| G03 | `ba` | before / after slider |
| G04 | `poll` | poll bars (no invented %) |
| G05 | `predict` | predict then answer |
| G06 | `mystery` | question then reveal |
| G07 | `promise` | locked then unlocked |
| G08 | `challenge` | challenge ring |
| G09 | `chips` | keyword pills |
| G10 | `corner` | corner labels |
| G11 | `buttons` | Subscribe / Follow |
| G12 | `ring` | countdown ring |
| G13 | `counter / bigcount / gain` | numbers and gains |

## H. Paper cards (work on every theme)
Picture: `blocks-sheet-2.png / blocks-sheet-3.png`

| code | name | use for |
|---|---|---|
| H01 | `quote` | quote card |
| H02 | `chatwin` | AI chat window |
| H03 | `minichart` | mini chart |
| H04 | `skeleton` | skeleton loading |
| H05 | `filegrid` | file grid |
| H06 | `bigcount` | big counter |
| H07 | `note` | note card |

## I. Card shapes (scene `grid=` / `cw=`; automatic rotation when a scene has 2+ cards)
| code | name | what it is |
|---|---|---|
| I01 | `squares` | equal squares side by side |
| I02 | `pairs` | two columns |
| I03 | `narrow` | one column, 60 % wide (`cw=0.6`) |
| I04 | `tiles` | all cards as tiles in a row (`grid="tiles"`) |

## J. Backgrounds (config `bg_style`, any colour; or your own PNG with `background_file`)
Picture: `backgrounds.png` (all 25), `bg-hud-live.png`. Any background works with any theme; the theme only sets the default.

| code | name | look |
|---|---|---|
| J01 | `hud_live` | DEFAULT of the `orange` theme: HUD circuit plate, animated pulses, particles, and tool chips with icons that change per scene (from scene `chips`, then tools named in the text, then `TECH`) |
| J02 | `paper` | cream paper with grid and dots (default of `paper_orange`) |
| J03 | `circuit` | circuit lines |
| J04 | `grid` | fine grid |
| J05 | `hex` | hexagons |
| J06 | `dots` | dot field |
| J07 | `waves` | soft waves |
| J08 | `aurora` | colour glow |
| J09 | `blueprint` | blueprint grid |
| J10 | `terminal` | scanlines and code columns |
| J11 | `minimal` | almost plain |
| J12 | `cream` | soft cream with a fine grid and an orange glow (default of `soft_cream`) |
| J16-J25 | `tech:<name>` | technology motifs at the edges (nextjs, react, laravel, wp, docker, node, rest, db, redis, git), 16:9 only |
| J13-J15 | images | `assets/backgrounds/default.png`, `hud_dark.png`, `hud_plate.png` via `background_file` |
A theme's own background replaces `hud_live` unless `"bg_style_locked": true`.

## K. Themes (config `theme`)
| code | name | look |
|---|---|---|
| K01 | `orange` | MAIN: dark charcoal, orange `#FF8A11` accent, `hud_live` background |
| K02 | `paper_orange` | SECOND: cream paper, thick black borders, hard shadows, orange highlighter |
| K03 | `soft_cream` | THIRD (v2.1.0): cream, white rounded cards, light shadow, orange glow, dark H logo, soft buttons and end card, `cream` background |
Other colours: `accent`, `card_color`, `bg_color`. Per-series look: `"series": "name"` in the config.

## L. Automatic (no code needed)
Subscribe / Follow buttons (`SUB_T`, `FOL_T`), chapter banner "part N of M", scene-progress dots, next-scene pill, scene link frame, camera push-in, alternating entry directions, SFX from the scene file, end card with logo and sign-off, part splitting (max 180 s), per-scene render cache.

## M. Scene file keys
Scene: `style, t0, t1, stage, head, head_t, blocks, grid, cw, reserve, reserve_reel, longcards, chips`. File: `DUR, T_END, TAG1, TAG2, STAGES, TECH, SC, SUB_T, FOL_T`. Scenes must touch: scene N `t1` = scene N+1 `t0`.

## N. Config keys (`ctrlh.config.json`)
`theme, accent, card_color, bg_color, card_style, card_styles, bg_style, bg_style_locked, background_file, assets, font_ar, font_latin, signoff_1, signoff_2, label_ok, label_wrong, label_chapter, out_w, subscribe_t, follow_t, formats, disabled_blocks, workers, dims, video_type, max_part_seconds, series, series_name`. Every key also works as an env var `CTRLH_<KEY>`; the env wins.

## O. Commands (from the kit root; scene file given by module name, `.py` or `.json`)
| command | does |
|---|---|
| `python3 engine/ctrlh_setup.py` | first-run setup (saves the config) |
| `python3 engine/suggest.py script.txt` | suggests scenes and blocks from a script |
| `python3 engine/align.py scenes voice.wav` | aligns scene times to the audio (`--whisper` for word timing, needs a local model) |
| `python3 engine/lint.py scenes --strict --sheet` | checks layout, timing, Arabic/Latin rules; contact sheet of all scenes |
| `python3 engine/preview.py scenes` | fast key frames, no full render |
| `python3 engine/build.py scenes --vo voice.wav [--formats wide] [--max-part 180]` | the whole pipeline |
| `python3 engine/srt.py scenes out.srt` | subtitles |
| `python3 engine/meta.py ...` | description, hashtags, `chapters.txt` (also run by build) |
| `python3 engine/docs_cards.py` | redraws `cards-dark.png` / `cards-paper.png` |
| `node node/example.js` | scenes written in JavaScript |

Full parameters of every block: `skills/ctrlh-video-style/REFERENCE.md`.

## N. Sounds (v2.1.0)
35 sounds in `assets/sfx/`, named `<category>_<NN>_<name>.mp3` (whoosh, transition, impact, riser, glitch, typing, click, pop, success, error, paper, pen). Full list: [SOUNDS.md](SOUNDS.md). Pin one: `SFX = [(12.5, "impact_01")]` in the scene file.

## O. Captions (v2.1.0, optional)
`engine/captions.py`: Arabic text in a rounded box, `[[key words]]` and every English word highlighted in orange. See [PIPELINE.md](PIPELINE.md#8-captions-optional).

## R. Neo-brutalist blocks (3.1; look: ink border + hard shadow, red = error, green = success, yellow = focus; best with `paper_yellow`)
| id | kind | what it shows | scene keys |
|---|---|---|---|
| R01 | `keycaps` | keyboard keys that sink one by one (`Ctrl + H`) | `keys`, `press` (times), `label`, `label_t` |
| R02 | `checklist` | boxes that tick (green) or cross (red) | `items:[{t, text, ok}]` |
| R03 | `scorecard` | big before -> after numbers | `cards:[{t, from, to, label, hot}]` |
| R04 | `tree` | folder tree on an ink panel, yellow marker on one line | `lines:[{t, text, depth, hl}]` |
| R05 | `sequence` | Client / Server / DB lifelines + arrows | `actors`, `msgs:[{t, from, to, text, back, err, ok}]` |
| R06 | `flipcard` | card that turns: MYTH (red tag) -> FACT (green tag, yellow) | `front`, `back` (`tag`, `text`, `sub`), `flip_t` |
| R07 | `cheatsheet` | key / value table (HTTP codes) | `rows:[{t, key, text, color}]` (colour by first digit if omitted) |
| R08 | `progress` | labelled bars that fill | `bars:[{t, label, to, t1, color}]` |
| R09 | `glossary` | a term with a yellow marker, its meaning, an optional code example | `term`, `text`, `example`, `ex_t` |
| R10 | `proscons` | two columns, green ticks / red crosses (re-skin of compare) | `pros:[(t, text)]`, `cons`, `pros_title`, `cons_title` |
| R11 | `tweet` | a post card with avatar, name, handle, likes (re-skin of quote) | `name`, `handle`, `text`, `likes`, `reposts`, `verified`, `t_like` |
| R12 | `roadmap` | horizontal nodes done / now / todo (re-skin of timeline; first node on the right) | `nodes:[{t, label, sub, state}]` |
| R13 | `faq` | questions that open to a yellow answer (re-skin of poll) | `items:[{t, q, a, a_t}]` |
Examples: `examples/docs_gallery_features.py` (one entry per kind). Sounds: every item gets a pop/click (or a meaning sound), keycaps click on each key, flipcard whooshes on the flip.

## P. Legacy card names
The old short names still work everywhere: classic = plain_dark, proposed = tag_header, glass = glass_blur, numbers = numbered_list, outline = outline_thin, solid = solid_orange, neon = neon_glow, paper = paper_note, soft = soft_rounded, terminal = terminal_window, steps = step_arrows, iconbox = icon_box. Use the new names in new files; the source of truth is `engine/card_names.py`.

## Variety rules (2026-11-09)
Each video: 8+ different block kinds, no kind in consecutive scenes, card style changes between scenes, at least 3 kinds not used in the previous video. Force specific kinds in question 4 if you want. `lint.py` prints `LINT: variety:` warnings.

## Q. SysDiagram parts (added from the Transactional Outbox reference, 2026-11-10; the 3 themes)
All of these are drawn by the one block `sysdiagram` (`engine/blocks_sysdiagram.py`, demo: `examples/sysdiagram_demo_scenes.py`).

| name | what it is |
|---|---|
| `sd_panel` | one big rounded panel holding the whole diagram |
| `sd_node` | node card: line icon + name, outline colour = state (idle / ok / err / hot / ghost), pulse on change, corner badge |
| `sd_table_group` | DB box with a "DB" tab and two tables (orders / outbox), row chips with status pills (placed / new / sent) |
| `sd_stage_pill` | tilted pill above the panel ("1/5 DUAL WRITE") that swaps with a pop |
| `sd_txn_pill` | BEGIN (grey) / COMMIT (green) / ROLLBACK (red) pill beside a node |
| `sd_pill` | small text pill under a node (filled, `tone:outline`, `tone:dim`) |
| `sd_sticker` | tilted result sticker ("Out of sync", "All or nothing") |
| `sd_ledger` | check strip with ID chips under a node (idempotency inbox) |
| `sd_badge` | round corner badges: ok / err / ghost / lock |

Animations (names): `pop_spring` (scale overshoot), `state_pulse` (outline ring on state change), `envelope_travel` (envelope with glow trail along orthogonal routes, optional stop with X), `lock_select` (dashed row selection + lock, check at commit), `status_flip` (new → sent), `fade_reset` (pills, badges, stickers and envelopes of the previous stage fade out at `resets`), `chip_stack` (ledger chips accumulate), `node_until` (a node fades out when the layout changes).
