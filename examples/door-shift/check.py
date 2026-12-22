# SPDX-License-Identifier: MIT
"""Recompute the five synthetic points in points.csv. Units are millimetres."""
import csv
from pathlib import Path


def main():
    old, aligned = {}, {}
    with Path(__file__).with_name("points.csv").open(encoding="utf-8", newline="") as source:
        for row in csv.DictReader(source):
            key = row["point"]
            old[key] = int(row["old_x"]), int(row["old_y"])
            aligned[key] = int(row["new_y"]) - 3000, 12000 - int(row["new_x"])
    for key in "ABC":
        if aligned[key] != old[key]:
            raise SystemExit(f"{key} 点不吻合，停止比较。{aligned[key]} ≠ {old[key]}")
    if len({points[k][1] for points in (old, aligned) for k in "DE"}) != 1:
        raise SystemExit("洞口两端未在同一水平线上，停止比较。")
    for points in (old, aligned):
        if points["D"][0] >= points["E"][0]:
            raise SystemExit("请检查左右洞口边的顺序。")
    print("A、B 对齐，C 点复核通过。")
    for key in "DE":
        print(f"{key} 水平位移 {aligned[key][0] - old[key][0]:+d} mm")
    for label, points in (("旧", old), ("新", aligned)):
        print(f"{label}版宽度 {points['E'][0] - points['D'][0]} mm")


if __name__ == "__main__":
    main()
