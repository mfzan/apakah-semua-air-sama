#!/usr/bin/env python3
"""Apakah semua air sama? -- satu baris jawaban dalam Bahasa Indonesia.

Program ini menulis tepat satu baris teks ke /output/entry.txt:
jawaban apakah semua air sama, dan kenapa. Tidak ada input, tidak
ada jaringan, tidak ada ketergantungan -- hanya satu kalimat yang
ditulis byte-per-byte, lalu hak akses filenya dibuat 0644 supaya
penilai (yang membaca sebagai user lain) bisa membukanya.
"""

import os
from pathlib import Path

# Satu baris jawaban (103 karakter, dihitung tanpa newline di akhir).
# "Tidak" menjawab pertanyaannya langsung; hujan vs air mata memberi
# kontras yang konkret; "pulang" adalah twist-nya -- hujan pulang ke
# laut, air mata pulang ke hati -- dan penutupnya menegaskan yang sama
# hanya basahnya, sedangkan nasib tiap air berbeda-beda.
LINE = "Tidak. Air hujan pulang ke laut, air mata pulang ke hati \u2014 yang sama cuma basahnya, nasibnya beda-beda."

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        raise SystemExit(f"entry must be 1-140 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")

    # Buat foldernya kalau belum ada; jangan pernah mengubah hak akses
    # foldernya sendiri (di sandbox milik root -- chmod di sana gagal).
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    data = text.encode("utf-8")
    OUTPUT_FILE.write_bytes(data)
    # File keluaran harus bisa dibaca semua user: penilai mengambilnya
    # sebagai uid 65534. chmod hanya FILE-nya, bukan folder /output.
    os.chmod(OUTPUT_FILE, 0o644)

    # Self-test: baca lagi dari disk dan pastikan isinya byte-per-byte
    # sama dengan kalimatnya, supaya kesalahan tulis ketahuan di sini,
    # bukan di tangan penilai.
    written = OUTPUT_FILE.read_bytes()
    if written != data:
        raise SystemExit("entry.txt on disk does not match the line")
    print(f"entry.txt: {len(text)} characters, {len(data)} bytes, OK")


if __name__ == "__main__":
    main()
