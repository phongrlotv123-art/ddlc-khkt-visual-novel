#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Mô-đun 2: Xử lý và tách nền ảnh nhân vật tự động.
- Đọc ảnh nguồn từ thư mục "Ảnh nhân vật" (không ghi đè ảnh gốc).
- Lấy mẫu màu nền từ 4 cạnh viền ảnh, thực hiện flood-fill từ biên ngoài
  theo ngưỡng khoảng cách màu Euclidean (và tinh chỉnh viền khép kín)
  để chuyển phần nền ngoài thành trong suốt (RGBA) mà không làm thủng
  màu mắt, áo, hay biểu cảm bên trong nhân vật.
- Xuất ảnh PNG trong suốt vào generated_assets/characters/ và game/generated_assets/characters/.
"""

import os
import unicodedata
from collections import deque
import numpy as np
from PIL import Image

NAME_MAP = {
    "minh quan": "minh_quan",
    "minh anh": "minh_anh",
    "gia huy": "gia_huy",
    "hoang nam": "hoang_nam",
    "thao vy": "thao_vy",
    "khanh linh": "khanh_linh",
    "ngoc diep": "ngoc_diep",
    "thanh truc": "thanh_truc",
    "phuong nhi": "phuong_nhi",
    "bao chau": "bao_chau",
    "tuan kiet": "tuan_kiet",
    "thuy duong": "thuy_duong",
}


def slugify_name(filename):
    stem = os.path.splitext(os.path.basename(filename))[0]
    norm = unicodedata.normalize("NFKD", stem)
    ascii_str = "".join(c for c in norm if not unicodedata.combining(c))
    ascii_str = ascii_str.replace("đ", "d").replace("Đ", "D").lower().strip()
    ascii_str = " ".join(ascii_str.replace("_", " ").replace("-", " ").split())
    return NAME_MAP.get(ascii_str, ascii_str.replace(" ", "_"))


def sample_border_color(arr_rgb):
    top = arr_rgb[0, :, :]
    bottom = arr_rgb[-1, :, :]
    left = arr_rgb[:, 0, :]
    right = arr_rgb[:, -1, :]
    border_pixels = np.concatenate([top, bottom, left, right], axis=0)
    return np.median(border_pixels, axis=0)


def remove_background_to_rgba(src_path, tolerance=18.0):
    img = Image.open(src_path).convert("RGBA")
    arr_rgba = np.array(img, dtype=np.float32)
    h, w, _ = arr_rgba.shape

    # If image already has substantial transparency on borders, preserve its alpha while cleaning fringe
    border_alpha = np.concatenate([arr_rgba[0, :, 3], arr_rgba[-1, :, 3], arr_rgba[:, 0, 3], arr_rgba[:, -1, 3]])
    if np.mean(border_alpha < 32.0) > 0.7:
        return img

    arr_rgb = arr_rgba[:, :, :3]
    bg_color = sample_border_color(arr_rgb)
    dist = np.sqrt(np.sum((arr_rgb - bg_color[None, None, :]) ** 2, axis=2))

    # Flood-fill from all 4 outer edges only
    is_bg_cand = dist < tolerance
    bg_mask = np.zeros((h, w), dtype=bool)
    q = deque()
    for x in range(w):
        if is_bg_cand[0, x] and not bg_mask[0, x]:
            bg_mask[0, x] = True; q.append((0, x))
        if is_bg_cand[h - 1, x] and not bg_mask[h - 1, x]:
            bg_mask[h - 1, x] = True; q.append((h - 1, x))
    for y in range(h):
        if is_bg_cand[y, 0] and not bg_mask[y, 0]:
            bg_mask[y, 0] = True; q.append((y, 0))
        if is_bg_cand[y, w - 1] and not bg_mask[y, w - 1]:
            bg_mask[y, w - 1] = True; q.append((y, w - 1))

    while q:
        cy, cx = q.popleft()
        for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
            if 0 <= ny < h and 0 <= nx < w and not bg_mask[ny, nx] and is_bg_cand[ny, nx]:
                bg_mask[ny, nx] = True
                q.append((ny, nx))

    # Clear genuine enclosed background holes matching border color closely (dist < 18 and area >= 150px,
    # e.g., spaces between legs or arms) without touching eyes/shirts
    visited = bg_mask | (dist >= 8.0)
    ys_cand, xs_cand = np.where(~visited)
    for sy, sx in zip(ys_cand.tolist(), xs_cand.tolist()):
        if visited[sy, sx]:
            continue
        comp_pts = []
        sq = [(sy, sx)]
        visited[sy, sx] = True
        while sq:
            cy, cx = sq.pop()
            comp_pts.append((cy, cx))
            for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
                if 0 <= ny < h and 0 <= nx < w and not visited[ny, nx]:
                    visited[ny, nx] = True
                    sq.append((ny, nx))
        if len(comp_pts) >= 150:
            for py, px in comp_pts:
                bg_mask[py, px] = True

    alpha = np.where(bg_mask, 0, 255).astype(np.uint8)
    out_rgba = np.dstack([arr_rgb.astype(np.uint8), alpha])
    out_img = Image.fromarray(out_rgba, "RGBA")

    # Tight crop around character with small clean padding
    fg_y, fg_x = np.where(~bg_mask)
    if len(fg_y) > 0:
        bx1 = max(0, int(fg_x.min()) - 4)
        by1 = max(0, int(fg_y.min()) - 4)
        bx2 = min(w, int(fg_x.max()) + 5)
        by2 = min(h, int(fg_y.max()) + 1)
        out_img = out_img.crop((bx1, by1, bx2, by2))
    return out_img


def process_all(base_dir):
    src_dir = os.path.join(base_dir, "Ảnh nhân vật")
    out_dirs = [
        os.path.join(base_dir, "generated_assets", "characters"),
        os.path.join(base_dir, "game", "generated_assets", "characters"),
    ]
    for od in out_dirs:
        os.makedirs(od, exist_ok=True)

    processed = []
    for fname in sorted(os.listdir(src_dir)):
        if not fname.lower().endswith((".png", ".jpg", ".jpeg", ".webp")):
            continue
        slug = slugify_name(fname)
        src_path = os.path.join(src_dir, fname)
        rgba_img = remove_background_to_rgba(src_path)
        for od in out_dirs:
            out_path = os.path.join(od, f"{slug}.png")
            rgba_img.save(out_path, "PNG")
        processed.append((fname, slug, rgba_img.size))
    return processed


if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    res = process_all(root)
    for fn, slug, sz in res:
        print(f"[Module 2] {fn} -> generated_assets/characters/{slug}.png {sz}")
