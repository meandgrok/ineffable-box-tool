![INEFFABLE BOX](header.png)

[![Companion ROM · ROM DECK](https://img.shields.io/badge/Companion%20ROM-ROM%20DECK-6d28d9?style=flat-square&labelColor=b45309)](https://github.com/meandgrok/rom-deck-surface)

# INEFFABLE BOX · ineffable-box

**Early-stage production — runs.**

ineffable-box is a tiny always-on-top companion reporter for the ineffable: omens, hymns, and secrets. Not a terminal, not an inventory. You ship the notice at the moment you notice it.

Yellow butterfly out the window → Oman → type → **THROW IN**.

Built by Dani and Grok · ALICE_BOX ([alicebox.io](https://alicebox.io), [dani@alicebox.io](mailto:dani@alicebox.io)), shared as part of [me & grok](https://github.com/meandgrok).

![ineffable-box open on the OMAN face, with the notice box, tags, and the sample omen in RECENT](screenshot.png)

## Three faces

| Face | Whom | Paper |
| --- | --- | --- |
| **OMAN** | Oman O’mente | `prod/paper/omens/*.ineff.json` |
| **JASMINE** | Princess Jasmine | `prod/paper/hymns/` |
| **TEEHEE** | Lil’ Secret Keeper | `prod/paper/secrets/` |

Pick a face (or switch from the deck menu), write the **Notice**, add optional **Tags**, and press the face's button (**FILE IT**, **OFFER**, or **slip it in**). Ctrl+Enter also throws it in. Each face has its own kicker line and button label.

## Narrative chip codes

Drops are not opaque hex. The filename and the `id` / `chip` read like a little story:

`OMN-yellow-swallowtail-YSW-260726-a3f2`

| Bit | Meaning |
| --- | --- |
| `OMN` / `HYM` / `SCR` | which face (service pipe) |
| slug | words from the notice |
| initials | first letter of each word |
| date | `yymmdd` of the event |
| salt | short collision guard |

Each drop is its own small `.ineff.json` file and also stores `source: ineffable-box`, `chip_face` (OMAN / JASMINE / TEEHEE), and `whom`, so a later card can still tell which pipe it came from and what it said. `prod/tools/remint_chips.py` re-mints older opaque ids into narrative chips.

This copy ships with one sample omen, *yellow swallowtail out the window*. Anything else you throw in stays on your own computer and is ignored by git.

## Requirements

- Python 3.9 or newer (standard library only).
- A web browser for standalone mode.
- Optional: [ROM DECK](https://github.com/meandgrok/rom-deck-surface), which provides the Deck Host window runtime (`shell/deck_host.py`) for the small always-on-top companion window.

## Quick start (standalone, browser)

**Linux / macOS**

```
./run.sh
```

**Windows:** double-click `run-browser.bat`.

**Any system:**

```
python run-standalone.py
```

This starts the server and opens [http://127.0.0.1:43120/](http://127.0.0.1:43120/) in your browser. Use `python run-standalone.py --no-open` to start it without opening a browser, and press Ctrl+C to stop it. You can also run `python prod/box_sys/server.py` directly and open the address yourself.

The server listens on `127.0.0.1` only. ineffable-box keeps its paper inside its own folder and does not use or create a `.mypi/` folder.

## Deck Host window (optional, small and on top)

Put this folder inside ROM DECK's `roms/` folder, or clone ROM DECK next to this folder. Then on Windows double-click `run.bat`, or run:

```
python prod/run-in-deck-host.py
```

The launcher looks for the Deck Host in this order: the `INEFFABLE_DECK_HOST` environment variable (full path to `deck_host.py`), a parent ROM DECK folder when this ROM sits in its `roms/` folder, then a sibling `rom-deck-surface` folder. The window opens with the `companion` profile (small, always on top); set `DECK_HOST_PROFILE=desk` if you want it bigger. If the Deck Host cannot be found, it says so and exits without creating anything; use the standalone browser mode instead.

## Files

| Path | Role |
| --- | --- |
| `header.png` | README header banner |
| `screenshot.png` | live screenshot of the OMAN face |
| `run.sh` | standalone browser launcher (Linux / macOS) |
| `run-browser.bat` | standalone browser launcher (Windows) |
| `run-standalone.py` | starts the server and opens it in the browser |
| `run.bat` | Deck Host launcher (Windows) |
| `prod/run-in-deck-host.py` | finds the Deck Host and opens ineffable-box inside it |
| `prod/run-browser.bat`, `prod/run-ineffable.bat` | original launchers kept from the source folder |
| `prod/box_sys/` | local server (`server.py`) and the drop window (`index.html`, `app.css`, `app.js`) |
| `prod/paper/` | `omens/`, `hymns/`, `secrets/`: one `.ineff.json` per drop |
| `prod/tools/remint_chips.py` | re-mints older drop ids into narrative chip codes |
