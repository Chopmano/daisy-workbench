"""
สคริปต์สร้าง Favicon ประจำโปรเจกต์ (PJ Number Badge) และไอคอน Extension สำหรับโปรเจกต์ Hybrid
"""

import argparse
import os
import urllib.parse


def parse_hex_color(hex_color: str) -> tuple[int, int, int, int]:
    """แปลงค่าสี Hex (#RRGGBB) เป็น RGBA"""
    cleaned = hex_color.strip().lstrip("#")
    if len(cleaned) != 6:
        raise ValueError(f"Invalid hex color '{hex_color}' (expected #RRGGBB)")
    r = int(cleaned[0:2], 16)
    g = int(cleaned[2:4], 16)
    b = int(cleaned[4:6], 16)
    return (r, g, b, 255)


def build_favicon_link(badge: str, hex_color: str) -> str:
    """สร้างแท็ก <link rel='icon'> แบบ inline SVG Data URI"""
    normalized_color = f"#{hex_color.strip().lstrip('#').lower()}"
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
        f'<rect width="64" height="64" rx="16" fill="{normalized_color}"/>'
        '<text x="32" y="43" text-anchor="middle" '
        'font-family="system-ui,Segoe UI,Arial,sans-serif" '
        f'font-size="34" font-weight="800" fill="#ffffff">{badge}</text>'
        "</svg>"
    )
    encoded = urllib.parse.quote(svg, safe="")
    return f'<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,{encoded}" />'


def generate_extension_pngs(badge: str, hex_color: str, ext_dir: str) -> list[str]:
    """เรนเดอร์ PNG ขนาด 16, 48, 128 ลงโฟลเดอร์ extension/icons ด้วย Pillow"""
    from PIL import Image, ImageDraw, ImageFont

    fill_rgba = parse_hex_color(hex_color)
    font_candidates = [
        r"C:\Windows\Fonts\segoeuib.ttf",
        r"C:\Windows\Fonts\arialbd.ttf",
        r"C:\Windows\Fonts\calibrib.ttf",
    ]
    font_path = next((p for p in font_candidates if os.path.exists(p)), None)

    # เรนเดอร์ที่ 512x512 (8x ของ viewBox 64x64) แล้วค่อยย่อให้คมชัด
    canvas_size = 512
    scale = canvas_size / 64.0
    img = Image.new("RGBA", (canvas_size, canvas_size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    draw.rounded_rectangle(
        [0, 0, canvas_size - 1, canvas_size - 1],
        radius=int(16 * scale),
        fill=fill_rgba,
    )

    font_size = int(34 * scale)
    font = ImageFont.truetype(font_path, font_size) if font_path else ImageFont.load_default()
    bbox = draw.textbbox((0, 0), badge, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    tx = (canvas_size - tw) / 2 - bbox[0]
    ty = (canvas_size - th) / 2 - bbox[1]
    draw.text((tx, ty), badge, font=font, fill=(255, 255, 255, 255))

    os.makedirs(ext_dir, exist_ok=True)
    saved_paths: list[str] = []
    for size in (16, 48, 128):
        resized = img.resize((size, size), Image.Resampling.LANCZOS)
        target = os.path.join(ext_dir, f"icon{size}.png")
        resized.save(target, format="PNG")
        saved_paths.append(target)
    return saved_paths


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate PJ number badge favicon SVG tag and optional Hybrid extension PNG icons."
    )
    parser.add_argument("badge", help="Project number or short badge text (e.g. 21, 27)")
    parser.add_argument("color", help="Hex accent color (e.g. #059669, #db2777)")
    parser.add_argument(
        "--ext-dir",
        default="",
        help="Optional path to extension/icons directory to generate icon16/48/128.png",
    )
    args = parser.parse_args()

    # ตรวจสอบค่าสีให้ถูกต้องก่อนเริ่มสร้าง
    parse_hex_color(args.color)

    print("<!-- Local Web Studio Favicon -->")
    print(build_favicon_link(args.badge, args.color))

    if args.ext_dir:
        paths = generate_extension_pngs(args.badge, args.color, args.ext_dir)
        print("\nGenerated Extension Icons:")
        for p in paths:
            print(f" - {p}")


if __name__ == "__main__":
    main()
