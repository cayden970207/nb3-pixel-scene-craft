#!/usr/bin/env python3
"""ImageMagick raw-RGB utilities for the V3.0 Pure-2D 5.25x Domino Reforge Pipeline.

Zero PIL/FreeType dependencies — pipes raw 8-bit RGB through ImageMagick (`magick`).
Subcommands:
  grid             Downsample Step 1 shell to 640x360 and draw a 64x36 red coordinate grid at 2x.
  hybrid-guide     Build a 1344x756 (5.25x) Hybrid Domino Guide for a 256x144 tile
                   (Point on already-finished top/right overlap strips, Mitchell on raw shell).
  verify-composite Box-downsample a generated tile to 256x144, measure (dx,dy) shift & MAE on
                   anchor bounds, and composite safely onto the 640x360 master canvas.
  seam-audit       Generate 1920x1080 Point master, optional 2x side-by-side comparison, and
                   a 300% 4-junction seam audit contact sheet.
"""
import argparse
import os
import shutil
import subprocess
import tempfile

MAGICK = shutil.which("magick") or "/opt/homebrew/bin/magick"
W, H = 640, 360
TW, TH = 256, 144


def cmd_grid(args: argparse.Namespace) -> None:
    subprocess.run([MAGICK, args.src, "-filter", "Mitchell", "-resize", f"{W}x{H}!", args.out_640], check=True)
    raw = bytearray(subprocess.check_output([MAGICK, args.out_640, "-depth", "8", "rgb:-"]))
    for x in range(0, W, 64):
        for y in range(H):
            i = (y * W + x) * 3
            raw[i : i + 3] = b"\xff\x50\x50"
    for y in range(0, H, 36):
        for x in range(W):
            i = (y * W + x) * 3
            raw[i : i + 3] = b"\xff\x50\x50"
    subprocess.run(
        [MAGICK, "-size", f"{W}x{H}", "-depth", "8", "rgb:-", "-filter", "Point", "-resize", "1280x720!", args.out_grid],
        input=bytes(raw),
        check=True,
    )
    print(f"Saved 640px shell ({args.out_640}) and 2x grid ({args.out_grid})")


def _scale_crop(src: str, cw: int, ch: int, cx: int, cy: int, flt: str, out_path: str) -> None:
    rw, rh = round(cw * 5.25), round(ch * 5.25)
    subprocess.run(
        [MAGICK, src, "-crop", f"{cw}x{ch}+{cx}+{cy}", "+repage", "-filter", flt, "-resize", f"{rw}x{rh}!", out_path],
        check=True,
    )


def cmd_hybrid_guide(args: argparse.Namespace) -> None:
    x0, y0 = args.x0, args.y0
    top_h, right_w = args.point_top, args.point_right
    with tempfile.TemporaryDirectory() as td:
        if top_h == 0 and right_w == 0:
            _scale_crop(args.canvas, TW, TH, x0, y0, "Mitchell", args.out)
        elif top_h > 0 and right_w == 0:
            p_top, p_bot = f"{td}/top.png", f"{td}/bot.png"
            _scale_crop(args.canvas, TW, top_h, x0, y0, "Point", p_top)
            _scale_crop(args.canvas, TW, TH - top_h, x0, y0 + top_h, "Mitchell", p_bot)
            subprocess.run([MAGICK, p_top, p_bot, "-append", args.out], check=True)
        elif top_h == 0 and right_w > 0:
            p_l, p_r = f"{td}/l.png", f"{td}/r.png"
            _scale_crop(args.canvas, TW - right_w, TH, x0, y0, "Mitchell", p_l)
            _scale_crop(args.canvas, right_w, TH, x0 + TW - right_w, y0, "Point", p_r)
            subprocess.run([MAGICK, p_l, p_r, "+append", args.out], check=True)
        else:
            p_top, p_bl, p_br, p_bot = f"{td}/top.png", f"{td}/bl.png", f"{td}/br.png", f"{td}/bot.png"
            _scale_crop(args.canvas, TW, top_h, x0, y0, "Point", p_top)
            _scale_crop(args.canvas, TW - right_w, TH - top_h, x0, y0 + top_h, "Mitchell", p_bl)
            _scale_crop(args.canvas, right_w, TH - top_h, x0 + TW - right_w, y0 + top_h, "Point", p_br)
            subprocess.run([MAGICK, p_bl, p_br, "+append", p_bot], check=True)
            subprocess.run([MAGICK, p_top, p_bot, "-append", args.out], check=True)
    info = subprocess.check_output([MAGICK, "identify", "-format", "%wx%h", args.out]).decode().strip()
    print(f"Hybrid guide saved: {args.out} ({info}, top_point={top_h}, right_point={right_w})")


def cmd_verify_composite(args: argparse.Namespace) -> None:
    subprocess.run([MAGICK, args.tile_raw, "-filter", "Box", "-resize", f"{TW}x{TH}!", args.tile_256], check=True)
    ref = subprocess.check_output([MAGICK, args.canvas, "-depth", "8", "rgb:-"])
    tile = subprocess.check_output([MAGICK, args.tile_256, "-depth", "8", "rgb:-"])
    x0, y0 = args.x0, args.y0
    ax0, ay0, ax1, ay1 = args.anchor_box

    best = (1e18, 0, 0)
    for dy in range(-4, 5):
        for dx in range(-4, 5):
            s = 0
            n = 0
            for ty in range(ay0, ay1, 2):
                ry = y0 + ty + dy
                if not (0 <= ry < H):
                    continue
                for tx in range(ax0, ax1, 2):
                    rx = x0 + tx + dx
                    if not (0 <= rx < W):
                        continue
                    ti = (ty * TW + tx) * 3
                    ri = (ry * W + rx) * 3
                    s += abs(tile[ti] - ref[ri]) + abs(tile[ti + 1] - ref[ri + 1]) + abs(tile[ti + 2] - ref[ri + 2])
                    n += 1
            sc = s / max(1, n)
            if sc < best[0]:
                best = (sc, dx, dy)

    mae, dx, dy = best
    print(f"Measured shift: ({dx:+d}, {dy:+d}) MAE={mae:.2f}")

    out = bytearray(ref)
    px0, py0, px1, py1 = args.paste_box
    for ty in range(py0, py1):
        ry = y0 + ty + dy
        if not (0 <= ry < H):
            continue
        for tx in range(px0, px1):
            rx = x0 + tx + dx
            if not (0 <= rx < W):
                continue
            ti = (ty * TW + tx) * 3
            ri = (ry * W + rx) * 3
            out[ri : ri + 3] = tile[ti : ti + 3]

    subprocess.run([MAGICK, "-size", f"{W}x{H}", "-depth", "8", "rgb:-", args.out], input=bytes(out), check=True)
    print(f"Composited master saved: {args.out}")


def cmd_seam_audit(args: argparse.Namespace) -> None:
    subprocess.run([MAGICK, args.master, "-filter", "Point", "-resize", "1920x1080!", args.out_1080p], check=True)
    with tempfile.TemporaryDirectory() as td:
        if args.ref_640 and args.out_compare:
            c1, c2 = f"{td}/ref.png", f"{td}/v3.png"
            subprocess.run([MAGICK, args.ref_640, "-filter", "Point", "-resize", "1280x720!", c1], check=True)
            subprocess.run([MAGICK, args.master, "-filter", "Point", "-resize", "1280x720!", c2], check=True)
            subprocess.run([MAGICK, c1, "-size", "16x720", "xc:#141a23", c2, "+append", args.out_compare], check=True)

        junctions = [(140, 88), (335, 88), (136, 196), (340, 196)]
        crops = []
        for idx, (cx, cy) in enumerate(junctions, 1):
            p = f"{td}/j{idx}.png"
            subprocess.run([MAGICK, args.master, "-crop", f"120x90+{cx}+{cy}", "+repage", "-filter", "Point", "-resize", "300%", p], check=True)
            crops.append(p)
        top, bot = f"{td}/top.png", f"{td}/bot.png"
        subprocess.run([MAGICK, crops[0], "-size", "10x270", "xc:#141a23", crops[1], "+append", top], check=True)
        subprocess.run([MAGICK, crops[2], "-size", "10x270", "xc:#141a23", crops[3], "+append", bot], check=True)
        subprocess.run([MAGICK, top, "-size", "730x10", "xc:#141a23", bot, "-append", args.out_audit], check=True)
    print(f"Saved 1080p ({args.out_1080p}) and 300% seam audit ({args.out_audit})")


def main() -> None:
    ap = argparse.ArgumentParser(description="V3.0 5.25x Domino Tile Tools")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("grid")
    p.add_argument("--src", required=True)
    p.add_argument("--out-640", required=True)
    p.add_argument("--out-grid", required=True)
    p.set_defaults(func=cmd_grid)

    p = sub.add_parser("hybrid-guide")
    p.add_argument("--canvas", required=True)
    p.add_argument("--x0", type=int, required=True)
    p.add_argument("--y0", type=int, required=True)
    p.add_argument("--point-top", type=int, default=0)
    p.add_argument("--point-right", type=int, default=0)
    p.add_argument("--out", required=True)
    p.set_defaults(func=cmd_hybrid_guide)

    p = sub.add_parser("verify-composite")
    p.add_argument("--canvas", required=True)
    p.add_argument("--tile-raw", required=True)
    p.add_argument("--tile-256", required=True)
    p.add_argument("--x0", type=int, required=True)
    p.add_argument("--y0", type=int, required=True)
    p.add_argument("--anchor-box", type=int, nargs=4, default=[8, 8, 248, 136], metavar=("X0", "Y0", "X1", "Y1"))
    p.add_argument("--paste-box", type=int, nargs=4, default=[0, 0, 256, 144], metavar=("X0", "Y0", "X1", "Y1"))
    p.add_argument("--out", required=True)
    p.set_defaults(func=cmd_verify_composite)

    p = sub.add_parser("seam-audit")
    p.add_argument("--master", required=True)
    p.add_argument("--out-1080p", required=True)
    p.add_argument("--out-audit", required=True)
    p.add_argument("--ref-640", default=None)
    p.add_argument("--out-compare", default=None)
    p.set_defaults(func=cmd_seam_audit)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
