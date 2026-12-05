# La Magie de Pluuume — Project notes

A French, Christmas-themed learning game (math + reading/writing) for a 7-year-old girl with dyslexia.
Single file (`index.html`), no build step, hosted on GitHub Pages.

- **Play:** https://raymalonemac.github.io/pluuume/
- **Repo:** https://github.com/raymalonemac/pluuume
- **Credit:** Designed by Ray Malone

---

## 1. Goals and rules

- **Everything in French** (UI, voice, words). Quebec context (fr-CA voice preferred, words like *mitaine*).
- **Dyslexia-friendly:** large, spaced, readable fonts (Lexend / Andika / Comic); cream backgrounds; every instruction is **spoken**; no timers; no penalties; after 2 wrong tries the right answer glows; syllables in alternating colours; mnemonics for confusable letters (b comme bonbon, d comme dinde, p comme père Noël, q comme quatre).
- **Fun:** bright pink/purple/teal "fairy dust" look, falling snow, sparkle trail under the finger, sounds, two animated characters.
- **Name:** entered at the start. Spoken **only sometimes** (at least every 4 sentences, never twice in a row) — never on every line.
- **Pluuume's speech is not written on screen** — he only talks. (Bubble returns only if the voice is turned off.)
- Nothing on screen may be blocked by the roaming characters or the magic box.

## 2. Characters

| Character | Look | Behaviour |
|---|---|---|
| **Pluuume** (said "Pluuuuume", like *plume*) | Grey 3D-shaded plush sloth, brown eye mask, big golden eyes. **No costume** — only a magic wand. | Roams the screen: different sizes, sometimes only partly visible from an edge (upside-down from the top, like a real sloth). Moves on each screen/question and every 9–16 s, always to a free spot. Talks (mouth animates), giggles when tapped. |
| **Abby** | **English cream golden retriever** (based on photos of the family dogs): very light cream coat, feathered chest/tail, droopy ears, dark nose, **purple collar**. No antlers. | (1) **Walks across the screen** (side view, trotting legs, wagging tail) every 16–32 s, sometimes stops to bark. (2) **Peeks in** from the bottom (front view) after some right answers and at round end. Tap → bark + hearts. In the maze, Abby collects bones. |
| **Boîte magique** | Replica of the family's plywood box: black chalkboard label with the number in chalk, "dodos" in gold glitter cursive. | Countdown of *dodos* (sleeps) to Christmas. Always placed in free space; hops to a new spot as the game progresses. Tap → lid opens, sparkles + daily surprise (24 rotating). |

## 3. Games

Each round = 5 questions (tracing: 4, maze/mirror: 3). Stars per round: all first-try = 3★, ≥60% = 2★, else 1★.
Level goes **up** at ≥80% first-try, **down** at ≤25%. Each finished round adds a bauble to the Christmas tree (24 = star lights up).

| Section | Game (id) | What | Levels |
|---|---|---|---|
| 🔢 Nombres | **Compter** (`compte`) | Count objects (tap to mark them) | 1–5 · 3–10 · 8–15 (rows of 5) |
| | **Calculer** (`calcul`) | + / − with pictures; "Plus ou moins ?" missing sign | ≤5 · ≤10 · ±≤10 · ±≤20 |
| | **Dictée** (`dictee`) | Pluuume says a number, she writes it on a number pad into hundreds / tens / units boxes | mix of 2- and 3-digit numbers at every level (45% · 55% · 75% three digits); 3-digit numbers stay under 500 at levels 1–2 (100–999 at level 3); levels 2–3 add lots of 70–99 |
| | **Les parts** (`parts`) | Fractions with cakes / chocolate bars | count parts · colour ½ ¼ · pick the cake showing ½ ⅓ ¼ |
| | **Chiffres** (`chiffres`) | Trace digits in the 3D groove | 0–4 · 5–9 · all |
| 🔤 Lettres | **Lettres** (`ecrire`) | Trace lowercase letters in the groove, on writing lines | l i o c e · a u n m t s · b d p q |
| | **b ou d ?** (`lettres`) | Find all target letters in a grid | b/d with some p/q · b d p q · + m n |
| | **Syllabes** (`syllabes`) | Put syllables in order (coloured) | 2 syllables · 3+ |
| | **Mots** (`mots`) | Missing letter, then spell the word | short words · long words · build word |
| 🎨 Dessiner | **Labyrinthe** (`laby`) | Groove maze: collect Abby's bones 🦴 (often in dead ends), then the gift | 6×6 + 2 bones · 8×8 + 3 · 10×10 + 4 |
| | **Miroir** (`miroir`) | Draw the other half of a picture freehand over guide dots (**no grooves**) | dense dots · sparse dots |

### Random mode (Settings › 🎲 Jeux au hasard)
Menu shows one big **🎲 Jouer !** button instead of cards. Games are drawn from a shuffled "bag": every game plays once before the bag is reshuffled, and the same game never plays twice in a row across a reshuffle. Bag is saved per player (`P.bag`). Result screen button becomes **▶ Jeu suivant**.

## 4. Key engines

### Magic groove ("sillon magique") — `TraceBoard()`
Inspired by grooved handwriting copybooks.
- Shapes are SVG path strings (`GLYPH`, `MIRROR`) sampled to points with `getPointAtLength`.
- Groove drawn in layers (light lip, shadow lip, wall, floor, shine) so junctions stay clean → looks engraved.
- Pen **snaps into the groove**: only points within tolerance, in order, from the green start dot; fills with glossy glitter "gel ink". Numbered start dot + direction arrow.
- Pencil-scratch noise (filtered white noise), rising notes as it fills, sparkles at the nib.
- `mode: 'free'` = freehand drawing scored by coverage of guide dots (used by Miroir, with `noGroove`).
- Pen bar: **rainbow strip** (hue), 🌈 rainbow ink, 3 sizes. Saved per player (`P.pen`).
- Board size is computed from the space left below the title so the child never has to scroll.

### Maze — `ASK.laby`
Recursive-backtracker maze; corridors merged into straight runs and drawn with the groove renderer. Finger drags Abby cell by cell (back-tracking allowed); bones must all be collected before the gift counts.

### Free-space placement — `placeFairy()` / `placeBox()`
Collect rectangles of everything visible (titles, buttons, cards, tiles, bubbles, Abby, fullscreen button), scan a grid for a zero-overlap spot (shrinking if needed), pick randomly among free top-area spots when moving, nearest spot when just fixing an overlap. Pluuume also tries edge "peek" spots.

## 5. Voice (important, iOS limits)

Priority chain in `speak()`:
1. **Google Cloud Text-to-Speech** (official) if a key is entered in Settings → female Québec voice `fr-CA-Neural2-A` (falls back to `fr-CA-Wavenet-A`, `fr-CA-Standard-A`). Results cached in memory.
2. **Google Translate voice** (free, unofficial `translate_tts` audio, female French) — on by default. Page uses `no-referrer`.
3. **Device voice** (Web Speech API): best French female voice, Google voices first (desktop Chrome / Android), robotic Apple "Eloquence" voices and male voices avoided.

Why: **on iPhone/iPad every browser (Chrome included) uses WebKit**, so the Web Speech voice list is Safari's — Apple's built-in voices only, never Google's, and voices downloaded in iOS Settings are not exposed to web pages. Google's voice on iOS is only possible by playing it as **audio**.
iOS also blocks audio until a touch: a silent WAV is played on the first touch to unlock the shared `Audio` element.

### Getting a Google Cloud key (optional, most reliable)
1. https://console.cloud.google.com → create a project, enable billing (free tier: 1 M WaveNet/Neural characters per month — far more than this game uses).
2. Enable **Cloud Text-to-Speech API**.
3. APIs & Services → Credentials → **Create API key**.
4. Restrict it: *Application restrictions* → Websites → `raymalonemac.github.io/*`; *API restrictions* → Cloud Text-to-Speech API only.
5. In the game: Settings › 🔑 Clé Google Cloud → paste → **▶︎ Tester**.
The key is stored only in that device's browser (`localStorage`), never in the repo.

## 6. Data (localStorage key `etincelle_v1`)

```
{ players: { "<Nom>": { name, stars, ornaments, rounds, last, created,
                        games: { <id>: { level, rounds, correct, total } },
                        pen: { hue, size, rainbow }, bag: [ids…], lastGame } },
  current: "<Nom>",
  settings: { random, voice, gvoice, gkey, voiceName, slow, sfx, music, abby, font, size } }
```
Several children can play on the same device. Settings › 👧 Joueuses → 🗑️ (tap twice) deletes a player to start over.

## 7. Settings

Random mode · Pluuume's voice on/off · Google voice on/off · Google Cloud key · device voice picker · slow voice · sounds · music (Jingle Bells, public domain) · Abby on/off · font (Lexend / Andika / Comic) · text size · players.
Top-right **fullscreen** button (hidden on iPhone, which doesn't support it). Fullscreen also starts on "C'est parti !". On iPhone: Share › Add to Home Screen.

## 8. Development

- Edit `index.html` directly (CSS, SVG characters, and JS are all inline). No dependencies besides Google Fonts (Lexend, Andika, Pacifico).
- Push to `main` → GitHub Pages deploys in ~1 min.
- **Quick test (~9 s):** `python3 tests/smoke.py` — logs in with the on-screen keyboard, starts every game, answers one question, checks the tree, settings, random mode and that there are no JS errors.
- Deeper testing during development: headless Chrome (Playwright) scripts that play every game (simulated taps, groove tracing along the sampled points, BFS maze solving), check console errors, verify no overlap of Pluuume / the box with content, and screenshot iPad landscape/portrait + phone.
- QR code card to the game: `Pluuume-QR.png` (generated, verified by decoding).

## 9. Ideas / backlog

- *Diplôme de Noël* certificate with the child's name when the tree is full.
- Number bonds ("maison des nombres") if "parts" was meant that way.
- After Christmas: switch theme (winter / Valentine's / Easter).
- Optional parent page with progress over time.
