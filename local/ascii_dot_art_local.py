import io
import math
import os
import tkinter as tk
from tkinter import filedialog
import cv2
import numpy as np
from ascii_magic import AsciiArt
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageOps
from rembg import remove


def pick_image():
    try:
        root = tk.Tk()
        root.withdraw()
        root.attributes("-topmost", True)
        path = filedialog.askopenfilename(
            title="Select Character Image",
            filetypes=[("Images", "*.png *.jpg *.jpeg *.webp *.jfif *.bmp")],
        )
        root.destroy()
        if path:
            return path
    except Exception:
        pass
    return input("Enter image path: ").strip().strip('"')


def render_ascii_frames(character_img, temp_dir):
    width, height = character_img.size
    gold_mask = Image.new("L", (width, height), 0)
    gold_mask.putdata([
        255 if (r > 135 and g > 85 and b < 110 and r > b + 45) else 0
        for r, g, b in character_img.getdata()
    ])
    gold_mask = gold_mask.filter(ImageFilter.GaussianBlur(radius=1))

    body_mask = Image.new("L", (width, height), 0)
    body_mask.putdata([
        255 if (15 < r <= 190 and r > g and r > b and (r - b) >= 4) else 0
        for r, g, b in character_img.getdata()
    ])
    body_mask = body_mask.filter(ImageFilter.GaussianBlur(radius=4))

    frames, total = [], 12
    for i in range(total):
        frame = character_img.copy()
        pulse = (1 + math.sin(2 * math.pi * i / total)) / 2

        lifted = frame.point(lambda p: int(255 * ((p / 255.0) ** (1.0 - 0.50 * pulse))))
        lifted = ImageEnhance.Color(lifted).enhance(1.0 + 0.50 * pulse)
        frame = Image.composite(lifted, frame, body_mask)

        noise = Image.effect_noise((width, height), 100).convert("L").point(lambda p: 255 if p > 165 else 0)
        sparkle = ImageEnhance.Brightness(frame).enhance(2.4)
        frame = Image.composite(sparkle, frame, ImageChops.multiply(gold_mask, noise))

        temp_path = os.path.join(temp_dir, f"_temp_ascii_{i}.png")
        AsciiArt.from_pillow_image(frame).to_image_file(temp_path, columns=110, full_color=True, back="#000000")
        frames.append(Image.open(temp_path))

    return frames


def draw_dot_frame(pil_img, mask_img, cols=170, step=5):
    rows = int(cols * (pil_img.height / pil_img.width))
    small_rgb = np.array(pil_img.resize((cols, rows), Image.Resampling.LANCZOS))
    small_mask = np.array(mask_img.resize((cols, rows), Image.Resampling.LANCZOS))
    gray = cv2.cvtColor(small_rgb, cv2.COLOR_RGB2GRAY)
    edges = np.clip(np.abs(cv2.Laplacian(gray, cv2.CV_64F, ksize=3)) * 1.5, 0, 255).astype(np.uint8)

    canvas = Image.new("RGB", (cols * step, rows * step), (0, 0, 0))
    draw = ImageDraw.Draw(canvas)

    for r in range(rows):
        for c in range(cols):
            if small_mask[r, c] < 50:
                continue
            lum, is_edge = int(gray[r, c]), edges[r, c] > 55
            if is_edge:
                rad, rgb = 2, tuple(max(45, int(v * 0.85)) for v in small_rgb[r, c])
            elif lum > 140:
                rad, rgb = 2, tuple(int(v) for v in small_rgb[r, c])
            elif lum > 45:
                rad, rgb = 1, tuple(int(v) for v in small_rgb[r, c])
            else:
                rad, rgb = 1, tuple(max(35, int(v * 1.4)) for v in small_rgb[r, c])

            cx, cy = c * step + step // 2, r * step + step // 2
            draw.ellipse((cx - rad, cy - rad, cx + rad, cy + rad), fill=rgb)
    return canvas


def render_dot_frames(character_img):
    width, height = character_img.size
    buf = io.BytesIO()
    character_img.save(buf, format="PNG")
    body_mask = Image.open(io.BytesIO(remove(buf.getvalue()))).convert("RGBA").split()[3]

    hsv = cv2.cvtColor(np.array(character_img), cv2.COLOR_RGB2HSV)
    gold_mask = Image.fromarray(cv2.inRange(hsv, (12, 65, 70), (38, 255, 255))).filter(ImageFilter.GaussianBlur(1))

    frames, total = [], 12
    for i in range(total):
        frame = character_img.copy()
        noise = Image.effect_noise((width, height), 100).convert("L").point(lambda p: 255 if p > 165 else 0)
        sparkle = ImageEnhance.Brightness(frame).enhance(2.3)
        frame = Image.composite(sparkle, frame, ImageChops.multiply(gold_mask, noise))
        frames.append(draw_dot_frame(frame, body_mask))

    return frames


if __name__ == "__main__":
    output_dir = "output"
    os.makedirs(output_dir, exist_ok=True)
    art_count = 1

    while True:
        print(f"\n=== Select Character Image #{art_count} ===")
        img_path = pick_image()
        if not img_path or not os.path.exists(img_path):
            break

        img = ImageOps.exif_transpose(Image.open(img_path)).convert("RGB")
        style = input("Choose art style (1 = ASCII Art, 2 = Dot Art): ").strip()

        print("Rendering frames...")
        if style == "2":
            frames, tag = render_dot_frames(img), "dot"
        else:
            frames, tag = render_ascii_frames(img, output_dir), "ascii"

        base = os.path.splitext(os.path.basename(img_path))[0]
        gif_path = os.path.join(output_dir, f"{base}_{tag}_art_{art_count}.gif")
        png_path = os.path.join(output_dir, f"{base}_{tag}_image_{art_count}.png")

        print("\nSelect file format to save:\n  1 - Just Image (.png)\n  2 - Animated GIF (.gif)\n  3 - Both")
        fmt = input("Enter 1, 2, or 3: ").strip()

        if fmt in ("1", "3"):
            frames[len(frames) // 4].save(png_path)
            print(f"Saved: {os.path.abspath(png_path)}")
        if fmt != "1":
            frames[0].save(gif_path, save_all=True, append_images=frames[1:], duration=100, loop=0)
            print(f"Saved: {os.path.abspath(gif_path)}")

        # Clean up temporary ASCII frames
        for f in os.listdir(output_dir):
            if f.startswith("_temp_ascii_"):
                os.remove(os.path.join(output_dir, f))

        art_count += 1
        if input("\nDo you want to process another image? (yes/no): ").strip().lower() not in ("y", "yes"):
            print(f"Finished! All files saved in '{output_dir}/'.")
            break
