#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
mark_excalidraw.py — Thêm text label hiển thị cho UI Component ID trong file Excalidraw.

Yêu cầu: không cần package ngoài — chỉ dùng stdlib.

Điều kiện:
    Các element trong file .excalidraw phải có customData.componentId = "UI-NN"
    (được AI inject trước khi chạy script).
    Script sẽ thêm text label màu đỏ tại góc trên-trái của mỗi element đó.

Cách dùng:
    python3 mark_excalidraw.py <input.excalidraw> [output.excalidraw]
"""

import json
import random
import sys
import time
from pathlib import Path
from typing import Optional


def _random_seed() -> int:
    return random.randint(1, 2**31 - 1)


def _make_label_element(component_id: str, x: float, y: float) -> dict:
    """Tạo text element hiển thị UI Component ID tại góc trên-trái của element."""
    now = int(time.time() * 1000)
    return {
        "id": f"__label_{component_id}__",
        "type": "text",
        "x": x,
        "y": y - 18,
        "width": len(component_id) * 8,
        "height": 20,
        "angle": 0,
        "strokeColor": "#e03131",
        "backgroundColor": "transparent",
        "fillStyle": "solid",
        "strokeWidth": 1,
        "roughness": 0,
        "opacity": 100,
        "groupIds": [],
        "roundness": None,
        "seed": _random_seed(),
        "version": 1,
        "versionNonce": _random_seed(),
        "isDeleted": False,
        "boundElements": None,
        "updated": now,
        "link": None,
        "locked": True,
        "text": component_id,
        "fontSize": 12,
        "fontFamily": 3,
        "textAlign": "left",
        "verticalAlign": "top",
        "baseline": 14,
        "containerId": None,
        "originalText": component_id,
        "lineHeight": 1.25,
    }


def mark_excalidraw_ids(input_path: str, output_path: Optional[str] = None) -> None:
    input_file = Path(input_path)
    if not input_file.exists():
        print(f"Lỗi: Không tìm thấy file '{input_path}'")
        sys.exit(1)

    if output_path is None:
        output_path = str(
            input_file.with_name(input_file.stem + "_marked" + input_file.suffix)
        )

    data = json.loads(input_file.read_text(encoding="utf-8"))
    elements = data.get("elements", [])

    # Xóa label cũ do script tạo (idempotent re-run)
    elements = [e for e in elements if not e.get("id", "").startswith("__label_")]

    new_labels = []
    marked = 0

    for el in elements:
        custom = el.get("customData") or {}
        component_id = custom.get("componentId")
        if not component_id:
            continue
        x = el.get("x", 0)
        y = el.get("y", 0)
        new_labels.append(_make_label_element(component_id, x, y))
        marked += 1

    data["elements"] = elements + new_labels
    Path(output_path).write_text(
        json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"Đã thêm {marked} label UI Component ID → {output_path}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    in_path = sys.argv[1]
    out_path = sys.argv[2] if len(sys.argv) > 2 else None
    mark_excalidraw_ids(in_path, out_path)
