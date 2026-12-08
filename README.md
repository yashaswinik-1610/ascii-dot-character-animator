# Character ASCII & Dot Art Animator

Turn any character image into an **animated, glowing ASCII or dot-matrix artwork**, exported as a looping GIF and a static PNG. Gold and orange areas of the image get a twinkling sparkle effect, and the ASCII style adds a soft brightness "pulse" across the body.

Available in two versions, so you can run it however you like:

| Version | Best for | Folder |
|---|---|---|
| **Google Colab** | No installation, runs in the browser, works on any device | [`Colab/`](Colab/) |
| **Local (Desktop)** | Offline use, faster, saves straight to your disk | [`local/`](local/) |

---

## Features

- **Two art styles**
  - **ASCII Art**: full-color ASCII characters on a black background (110 columns), with a pulsing glow.
  - **Dot Art**: halftone-style colored dots with edge detection. The background is removed automatically with [`rembg`](https://github.com/danielgatis/rembg), so only the character remains.
- **Sparkle animation**: random twinkles on gold/orange regions (armor, jewelry, fur highlights, etc.).
- **12-frame looping GIF** plus a static PNG snapshot.
- **Batch workflow**: process as many images as you like in one session.
- Handles phone photos correctly (EXIF rotation is respected).

## Output

| File | Description |
|---|---|
| `<name>_ascii_art_N.gif` / `<name>_dot_art_N.gif` | Animated, looping GIF |
| `<name>_ascii_image_N.png` / `<name>_dot_image_N.png` | Static PNG frame |

### Demo

| Original | ASCII Art | Dot Art |
|:---:|:---:|:---:|
| <img src="assets/original.png" width="260"> | <img src="assets/ascii_demo.gif" width="260"> | <img src="assets/dot_demo.gif" width="260"> |

*Artwork credit is included both in the repository and below in the README too.*

---

## Quick Start

### Option 1: Google Colab (no setup)
1. Open a new notebook at [colab.research.google.com](https://colab.research.google.com).
2. Paste the contents of [`Colab/ascii_dot_art_colab.py`](Colab/ascii_dot_art_colab.py) into a cell and run it.
3. Upload your image, choose a style, download your art.

Full guide: [Colab/README.md](Colab/README.md)

### Option 2: Local
```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>/local
pip install -r requirements.txt
python ascii_dot_art_local.py
```

Full guide: [local/README.md](local/README.md)

---

## Repository Structure

```
.
├── Colab/
│   ├── README.md
│   └── ascii_dot_art_colab.py
├── assets/
│   ├── Credits & Attribution.txt
│   ├── ascii_demo.gif
│   └── ascii_demo.png
│   ├── dot_demo.gif
│   ├── dot_demo.png
│   └── original.png
├── local/
│   ├── README.md
│   ├── ascii_dot_art_local.py
│   └── requirements.txt
├── .gitignore           
├── LICENSE
└── README.md                    
```

## Tech Stack

[Pillow](https://python-pillow.org/) · [ascii-magic](https://github.com/LeandroBarone/python-ascii_magic) · [rembg](https://github.com/danielgatis/rembg) + [ONNX Runtime](https://onnxruntime.ai/) · [OpenCV](https://opencv.org/) · [NumPy](https://numpy.org/)

## Tips for Best Results

- Use a **clear, front-facing character image** with good contrast.
- For **Dot Art**, a subject that stands out from its background gives the cleanest cutout.
- The sparkle and glow color rules are tuned for **gold/orange/brown tones**. Characters in other colors will still convert fine, but the sparkle may be subtle or absent.
- Larger images take longer to process (the ASCII mode loops over every pixel in Python).

## Notes

- The first Dot Art run downloads the `rembg` background-removal model (~170 MB). This happens once and is cached afterwards.
- ASCII mode doesn't need the model, so it works right away.

## Customization

You can tweak these values directly in the code:

| Setting | Where | Effect |
|---|---|---|
| `columns=110` | `render_ascii_frames` | ASCII resolution (more = more detail, bigger file) |
| `cols=170`, `step=5` | `draw_dot_frame` | Dot grid density and dot spacing |
| `total = 12` | both render functions | Number of animation frames |
| `duration=100` | GIF save call | Milliseconds per frame (lower = faster) |
| Gold color thresholds | `gold_mask` | Which colors sparkle |

## Contributing

Issues and pull requests are welcome. Ideas: more color presets for the sparkle, a command-line interface, a web UI, adjustable settings via arguments.

## Credits & Attribution

**DISCLAIMER** : THE SAMPLE IMAGE USED IN THIS DEMO ABOVE BELONGS TO ITS RESPECTIVE CREATOR AND PUBLISHER. IT IS USED SOLELY FOR NON-COMMERCIAL DEMONSTRATION PURPOSES TO SHOWCASE THE ASCII & DOT-ART CONVERSION OUTPUT OF THIS TOOL.

1. **Sample Artwork:** Official Birthday Illustration (July 20, 2026)
2. **Series:** 'Nerd Project' (Korean: 너드 프로젝트)
3. **Author & Artist:** G Jyeo (그져 / [@g_jyeo](https://x.com))
4. **Publisher:** Polarfox / Arctic Fox Publishing


If you are the artist or rights holder and would like the image credited differently or removed, please open an issue and it will be taken down promptly.

## License

The **code** in this repository is released under the [MIT License](LICENSE). Demo artwork in `assets/` is excluded from that license (see Credits above).
