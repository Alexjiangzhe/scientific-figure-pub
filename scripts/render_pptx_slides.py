#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Render every slide of a single- or multi-slide .pptx file to 2200 px PNGs via macOS qlmanage.

Usage:
    python3 render_pptx_slides.py <input.pptx> <out_dir>
"""

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from pptx import Presentation


def render_pptx(pptx_path: Path, out_dir: Path, size: int = 2200) -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    prs = Presentation(str(pptx_path))
    n_slides = len(prs.slides)
    rendered: list[Path] = []
    stem = pptx_path.stem

    if n_slides == 0:
        raise ValueError(f"No slides found in {pptx_path}")

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        tmp_inputs: list[tuple[Path, Path]] = []

        if n_slides == 1:
            subprocess.run(
                ["qlmanage", "-t", "-s", str(size), "-o", str(tmp_dir), str(pptx_path)],
                check=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
            )
            src_png = tmp_dir / f"{pptx_path.name}.png"
            dst_png = out_dir / f"{stem}_slide1.png"
            shutil.move(str(src_png), str(dst_png))
            rendered.append(dst_png)
        else:
            for keep_idx in range(n_slides):
                sub_prs = Presentation(str(pptx_path))
                for idx in sorted(
                    [i for i in range(len(sub_prs.slides)) if i != keep_idx],
                    reverse=True,
                ):
                    r_id = sub_prs.slides._sldIdLst[idx].rId
                    sub_prs.part.drop_rel(r_id)
                    del sub_prs.slides._sldIdLst[idx]
                sub_pptx = tmp_dir / f"{stem}_slide{keep_idx + 1}.pptx"
                sub_prs.save(str(sub_pptx))
                tmp_inputs.append((sub_pptx, out_dir / f"{stem}_slide{keep_idx + 1}.png"))

            subprocess.run(
                ["qlmanage", "-t", "-s", str(size), "-o", str(tmp_dir)]
                + [str(p[0]) for p in tmp_inputs],
                check=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
            )
            for sub_pptx, dst_png in tmp_inputs:
                src_png = tmp_dir / f"{sub_pptx.name}.png"
                shutil.move(str(src_png), str(dst_png))
                rendered.append(dst_png)

    return rendered


def main():
    if len(sys.argv) < 3:
        print("Usage: python3 render_pptx_slides.py <input.pptx> <out_dir>", file=sys.stderr)
        sys.exit(2)
    pptx_path = Path(sys.argv[1]).resolve()
    out_dir = Path(sys.argv[2]).resolve()
    files = render_pptx(pptx_path, out_dir)
    for f in files:
        print(f)


if __name__ == "__main__":
    main()
