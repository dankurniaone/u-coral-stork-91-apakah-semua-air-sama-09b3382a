"""Satu baris jawaban: apakah semua air sama."""

import os
import sys

LINE = "Semua air sama, sampai segelas Rp35 ribu di restoran rasanya persis air keran rumah."


def main() -> int:
    if not 1 <= len(LINE) <= 140:
        print(f"gate gagal: panjang {len(LINE)} karakter, harus 1-140", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != LINE or not written.strip():
        print("gate gagal: isi entry.txt tidak cocok dengan baris", file=sys.stderr)
        return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
