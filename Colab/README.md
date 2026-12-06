# Colab Version

Run the ASCII / Dot Art animator entirely in your browser with Google Colab. Nothing to install on your computer.

## How to Run

1. Go to [colab.research.google.com](https://colab.research.google.com) and create a **New notebook**.
2. Copy the entire contents of [`ascii_dot_art_colab.py`](ascii_dot_art_colab.py) into a single code cell.
3. Press **Run**. The first line installs all dependencies automatically.
4. Follow the prompts below.

> If you've uploaded the `.py` file to Colab instead, run it in a cell with `%run ascii_dot_art_colab.py`.

## Step-by-Step Usage

1. **Upload**: a file picker appears. Choose your character image (PNG, JPG, WEBP, etc.).
2. **Choose style**: type `1` for **ASCII Art** or `2` for **Dot Art**.
3. **Wait**: 12 frames are rendered, then the animated GIF previews inline.
4. **Download?**: answer `yes` or `no`.
5. **Pick format**:
   - `1`: static image (`.png`)
   - `2`: animated GIF (`.gif`)
   - `3`: both
6. **Pick download method**:
   - `1`: **Instant Blue Button** (fastest). The file is saved directly from your browser's memory via a blue link that appears below.
   - `2`: **Colab Auto-Download**. Streams the file through Colab's file tunnel; slower for large GIFs.
7. Choose whether to upload another image.

## Output Files

Saved in Colab's `/content/` folder (temporary, deleted when the runtime resets):

- `<name>_ascii_art_N.gif` / `<name>_dot_art_N.gif`
- `<name>_ascii_image_N.png` / `<name>_dot_image_N.png`

**Download your files before closing the session.** Colab storage is not permanent.

## Performance Notes

- **Dot Art** downloads the `rembg` model (~170 MB) on its first run, so expect a short wait. It's cached for the rest of the session.
- **ASCII Art** starts immediately.
- Colab sessions reset after inactivity, so dependencies and the model must be re-downloaded in a new session.

## Troubleshooting

| Problem | Fix |
|---|---|
| `ModuleNotFoundError` after install | Go to **Runtime → Restart session**, then run the cell again |
| Blue download button does nothing | Try method `2` (Colab Auto-Download), or allow pop-ups/downloads for the Colab site |
| Auto-download stuck at 0% | Wait for the bar to reach 100% before pressing Enter; try a smaller image |
| Dot Art cutout looks rough | Use an image with a cleaner, higher-contrast background |
| Prompt not appearing | Scroll to the bottom of the cell output. The input box is at the end |
| Sparkle not visible | The effect targets gold/orange tones; characters without these colors will show little sparkle |

## Requirements

- A Google account (for Colab)
- A modern browser (Chrome recommended)

This version uses `google.colab.files`, so it **only works inside Colab**. For desktop use, see the [local version](../local/README.md).
