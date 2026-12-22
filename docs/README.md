# Token DOOM - web build (SDL engine: mouse + sound)

The live page. GitHub Pages serves this folder as is. Analog mouse-look and audio.

## Run locally

```
python -m http.server 8753 --directory .
# open http://127.0.0.1:8753/
```

Click Play. Mouse turns, click fires, Space opens doors, WASD moves, 1-7 weapons,
Esc menu. Sound is on. F1 in-game shows the full key list.

## How it works

- Engine: prebuilt [GMH-Code/Dwasm](https://github.com/GMH-Code/Dwasm), a
  PrBoom+/PrBoomX WebAssembly build (SDL2). Single-threaded, so no COOP/COEP
  headers, plain static hosting works.
- `index.html` reproduces Dwasm's `Module` wiring (pointer lock, console toggle,
  resize) but replaces the file-picker UI with a Token splash that auto-loads one
  merged IWAD into Emscripten MEMFS and boots PrBoom with `-iwad token-doom.wad`.
- `token-doom.wad` here is the merged IWAD (shareware E1 + our overrides). We
  don't overlay a PWAD:
  the mirror-split sprites would collide with the shareware IWAD's combined
  rotation lumps (PrBoom rejects two lumps per rotation), so the combined lumps
  are dropped inside the merged IWAD. PrBoom still reads the IWAD's DEHACKED lump,
  so pickup-message renames apply.

Prebuilt engine files (`index.js`, `index.wasm`, `index.data`) are from
dwasm.m-h.org.uk. `index.data` bundles PrBoom's helper `prboomx.wad`.

## Rebuild the WAD

```
DOOM_WAD=path/to/doom.wad python build/generate_assets.py   # src/ art, needed first
python build/make_wad.py                           # dist/token-doom.wad (vanilla PWAD)
MODE=merge IWAD_PATH=path/to/doom1.wad \
  OUT_WAD=docs/token-doom.wad python build/make_wad.py
```

`doom1.wad` is the source shareware IWAD, used only as the merge input (the page
does not fetch it, and it stays out of git).
