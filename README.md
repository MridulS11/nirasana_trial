# Nirasana

A single-page personal site in plain HTML, CSS and JavaScript. Open `index.html` to see it.

## Editing

- `styles.css` and `main.js` are edited by hand.
- `index.html` is generated, because most of the artwork is drawn by code. Make page text or artwork changes in `build/`, then rebuild:

```bash
python3 build/build.py
```

It needs only Python 3, with no extra packages.

| File | What it holds |
| --- | --- |
| `build/build.py` | The page itself: sections, text and most section artwork |
| `build/hero.py` | Welcome section and loading screen artwork |
| `build/motifs.py` | Shared shapes: elephant, tiger, peacock, diya and others |
| `build/thali.py` | The aarti thali on the loading screen |
| `build/city.py` | The city skyline |
| `build/colours.py` | Colours and font names used by the artwork |
