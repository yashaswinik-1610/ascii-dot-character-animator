# Local Version

Run the ASCII / Dot Art animator on your own computer. Files are saved straight to disk, with no uploads or downloads involved.

## Requirements

- **Python 3.9 or newer**
- `pip`
- Internet connection on first Dot Art run (to download the background-removal model, ~170 MB)
- **Linux only:** Tkinter for the file picker
  ```bash
  sudo apt install python3-tk
  ```
  (On Windows and macOS it ships with Python. If the picker can't open, the script falls back to asking you to type the path.)

## Installation

```bash
# 1. Clone the repo
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>/local

# 2. (Recommended) create a virtual environment
python -m venv venv
source venv/bin/activate        # macOS / Linux
venv\Scripts\activate           # Windows

# 3. Install dependencies
pip install -r requirements.txt
```

## Usage

```bash
python ascii_dot_art_local.py
```

1. A **file dialog** opens. Select your character image (`.png`, `.jpg`, `.jpeg`, `.webp`, `.jfif`, `.bmp`).
   - If the dialog can't open, you'll be asked to type or paste the image path.
2. Choose the style: `1` = **ASCII Art**, `2` = **Dot Art**.
3. Wait while 12 frames render.
4. Choose what to save:
   - `1`: static image (`.png`)
   - `2`: animated GIF (`.gif`)
   - `3`: both
5. Choose whether to process another image. Press **Enter** at the file dialog or answer `no` to quit.

## Output

Everything is saved in an `output/` folder next to where you run the script:

```
output/
├── <name>_ascii_art_1.gif
├── <name>_ascii_image_1.png
├── <name>_dot_art_2.gif
└── <name>_dot_image_2.png
```

The full path of each saved file is printed in the terminal. Temporary ASCII frames are cleaned up automatically.

## Performance Notes

- First **Dot Art** run downloads the `rembg` model (to `~/.u2net/`). Later runs are fast.
- Large images are slower, especially in ASCII mode. Resizing to around 1000 px on the long side is plenty.
- No GPU is required. `onnxruntime` runs on CPU.

## Troubleshooting

| Problem | Fix |
|---|---|
| `No module named 'tkinter'` | Linux: `sudo apt install python3-tk`. Or just type the path when prompted |
| File dialog doesn't appear (SSH/headless) | Expected. Type the image path in the terminal instead |
| `rembg` install fails | Upgrade pip (`pip install -U pip`) and make sure you're on Python 3.9+ |
| Model download fails | Check your internet or firewall; the model is fetched from GitHub releases |
| `AttributeError: Image.Resampling` | Your Pillow is too old. Run `pip install -U pillow` (needs 9.1+) |
| Sparkle not visible | The effect targets gold/orange tones; other colors will show little sparkle |
| Nothing saved | Check the `output/` folder in your current working directory |

## For the browser version 

See the [Colab version](../colab/README.md).
