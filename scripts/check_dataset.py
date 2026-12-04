#!/usr/bin/env python3
"""Kiểm tra bộ frame và danh sách nguồn của Lab Ngày 20."""

from __future__ import annotations

import argparse
import csv
import hashlib
import re
import sys
from pathlib import Path

REQUIRED_COLUMNS = {
    "clip_id",
    "video_file",
    "source_type",
    "url_or_owner",
    "licence_or_consent",
    "start_time",
    "scene",
    "conditions",
    "overlap",
}
ALLOWED_SOURCE_TYPES = {"tu_quay", "dashcam_nguoi_than", "creative_commons"}
EXPECTED_CLIPS = {f"c{number:02d}" for number in range(1, 11)}
EXPECTED_FRAMES = 20
EXPECTED_WIDTH = 1280


def jpeg_dimensions(path: Path) -> tuple[int, int]:
    """Read JPEG width and height without third-party imaging packages."""
    with path.open("rb") as image:
        if image.read(2) != b"\xff\xd8":
            raise ValueError("not a JPEG")

        while True:
            marker_start = image.read(1)
            if not marker_start:
                raise ValueError("JPEG ended before a frame header")
            if marker_start != b"\xff":
                continue

            marker = image.read(1)
            while marker == b"\xff":
                marker = image.read(1)
            if not marker:
                raise ValueError("JPEG ended before a frame header")

            code = marker[0]
            if code in {0xD8, 0xD9} or 0xD0 <= code <= 0xD7 or code == 0x01:
                continue

            length_bytes = image.read(2)
            if len(length_bytes) != 2:
                raise ValueError("invalid JPEG segment length")
            segment_length = int.from_bytes(length_bytes, "big")
            if segment_length < 2:
                raise ValueError("invalid JPEG segment length")

            if code in {
                0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
                0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF,
            }:
                header = image.read(5)
                if len(header) != 5:
                    raise ValueError("incomplete JPEG frame header")
                height = int.from_bytes(header[1:3], "big")
                width = int.from_bytes(header[3:5], "big")
                return width, height

            image.seek(segment_length - 2, 1)


def check(condition: bool, message: str, errors: list[str]) -> None:
    if not condition:
        errors.append(message)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sources", type=Path, default=Path("sources.csv"))
    parser.add_argument("--frames", type=Path, default=Path("frames"))
    args = parser.parse_args()

    errors: list[str] = []
    warnings: list[str] = []

    if not args.sources.is_file():
        print(f"LỖI: không tìm thấy danh sách nguồn: {args.sources}")
        return 1

    with args.sources.open(encoding="utf-8-sig", newline="") as source_file:
        reader = csv.DictReader(source_file)
        columns = set(reader.fieldnames or [])
        missing_columns = sorted(REQUIRED_COLUMNS - columns)
        check(not missing_columns, f"sources.csv thiếu cột: {', '.join(missing_columns)}", errors)
        rows = list(reader)

    ids = [row.get("clip_id", "").strip() for row in rows]
    check(len(rows) == 10, f"cần 10 dòng nguồn, hiện có {len(rows)}", errors)
    check(len(ids) == len(set(ids)), "mã clip_id bị trùng", errors)
    check(set(ids) == EXPECTED_CLIPS, "danh sách nguồn phải có đủ c01 đến c10", errors)
    video_files = [row.get("video_file", "").strip() for row in rows]
    check(len(video_files) == len(set(video_files)), "tên video_file bị trùng", errors)
    source_refs = [row.get("url_or_owner", "").strip() for row in rows]
    check(len(source_refs) == len(set(source_refs)), "URL/chủ sở hữu nguồn bị trùng", errors)

    for row in rows:
        clip_id = row.get("clip_id", "").strip()
        if not clip_id:
            continue
        prefix = f"{clip_id}: "
        check(bool(row.get("video_file", "").strip()), prefix + "chưa điền video_file", errors)
        check(bool(row.get("url_or_owner", "").strip()), prefix + "chưa điền URL/chủ sở hữu nguồn", errors)
        check(bool(row.get("licence_or_consent", "").strip()), prefix + "chưa điền giấy phép/đồng ý", errors)
        check(bool(row.get("start_time", "").strip()), prefix + "chưa điền start_time", errors)
        check(bool(row.get("scene", "").strip()), prefix + "chưa điền loại cảnh", errors)
        source_type = row.get("source_type", "").strip()
        check(source_type in ALLOWED_SOURCE_TYPES, prefix + f"source_type không hợp lệ: {source_type}", errors)

    overlap_ids = {
        row.get("clip_id", "").strip()
        for row in rows
        if row.get("overlap", "").strip().lower() == "yes"
    }
    check(len(overlap_ids) == 2, f"cần đúng 2 clip overlap, hiện có {len(overlap_ids)}", errors)

    scene_text = {
        row.get("clip_id", "").strip(): " ".join(
            (row.get("scene", ""), row.get("conditions", ""))
        ).lower()
        for row in rows
    }
    scene_categories = {
        "Giao lộ có đèn": re.compile(r"intersection|giao l[oộ]|with lights"),
        "Vạch làn rõ": re.compile(r"clear lanes|v[aạ]ch r[oõ]"),
        "Đường hẹp/vạch mờ/không vạch": re.compile(
            r"narrow|faded|h[eẻ]m|no lanes|kh[oô]ng v[aạ]ch|v[aạ]ch m[oờ]"
        ),
        "Có nhiều biển báo": re.compile(r"signs|bi[eể]n"),
    }
    for category, pattern in scene_categories.items():
        matching = sorted(clip_id for clip_id, text in scene_text.items() if pattern.search(text))
        minimum = 2
        check(
            len(matching) >= minimum,
            f"loại cảnh '{category}' cần ít nhất {minimum} clip, hiện có {len(matching)} ({', '.join(matching) or 'không có'})",
            errors,
        )
        print(f"{category}: {len(matching)} clip ({', '.join(matching) or 'không có'})")

    all_hashes: dict[str, Path] = {}
    total_frames = 0
    for clip_id in sorted(EXPECTED_CLIPS):
        clip_dir = args.frames / clip_id
        files = sorted(clip_dir.glob("*.jpg")) if clip_dir.is_dir() else []
        check(clip_dir.is_dir(), f"{clip_id}: thiếu thư mục frame", errors)
        check(
            len(files) == EXPECTED_FRAMES,
            f"{clip_id}: cần {EXPECTED_FRAMES} frame JPG, hiện có {len(files)}",
            errors,
        )
        total_frames += len(files)
        expected_names = [f"team_{clip_id}_{number:03d}.jpg" for number in range(1, 21)]
        actual_names = [path.name for path in files]
        check(actual_names == expected_names, f"{clip_id}: tên hoặc thứ tự frame không đúng mẫu", errors)

        for path in files:
            try:
                width, height = jpeg_dimensions(path)
                check(width == EXPECTED_WIDTH, f"{path}: cần chiều rộng {EXPECTED_WIDTH}px, hiện là {width}px", errors)
            except (OSError, ValueError) as error:
                errors.append(f"{path}: không đọc được kích thước JPEG ({error})")
                continue

            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            if digest in all_hashes:
                errors.append(f"nội dung frame bị trùng: {all_hashes[digest]} và {path}")
            else:
                all_hashes[digest] = path

    check(total_frames == 200, f"cần tổng cộng 200 frame, hiện có {total_frames}", errors)
    warnings.append("Script không tự xác minh URL nguồn hoặc tính hợp lệ của giấy phép đã khai báo.")

    for warning in warnings:
        print(f"LƯU Ý: {warning}")
    for error in errors:
        print(f"KHÔNG ĐẠT: {error}")
    if errors:
        print(f"Kiểm tra dữ liệu không đạt: có {len(errors)} lỗi.")
        return 1

    print(f"ĐẠT: {len(rows)} dòng nguồn, 2 clip overlap, {total_frames} frame; mỗi frame rộng {EXPECTED_WIDTH}px.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
