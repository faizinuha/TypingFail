# TYPEFALL: Kekacauan Bersama

Permainan mengetik bertema cyber-horror yang dibangun dengan Python + Pygame.
Ketik setiap frasa secepat dan seakurat mungkin sebelum nyawamu habis.

## Fitur

- Mode mengetik dengan sistem nyawa, WPM, dan akurasi.
- Highlight keyboard virtual untuk visual feedback tiap tombol.
- Musik latar menu & permainan.
- Scene pengaturan dasar (bahasa, suara, batas waktu).
- Dukungan `Backspace` untuk mengoreksi ketikan.
- Banyak frasa acak dalam beberapa bahasa (ID / EN / JP / ...).

## Persyaratan

- Python 3.10+
- Pygame 2.5+

## Instalasi

```bash
git clone https://github.com/faizinuha/TypingFail.git
cd TypingFail
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Menjalankan

```bash
python3 main.py
```

## Kontrol

| Aksi                       | Tombol                                 |
| -------------------------- | -------------------------------------- |
| Navigasi menu              | `↑` / `↓`                              |
| Pilih                      | `Enter` / `Space`                      |
| Mengetik saat permainan    | Tombol huruf sesuai teks               |
| Hapus ketikan terakhir     | `Backspace`                            |
| Kembali ke menu            | `Esc`                                  |
| Ubah pengaturan            | `←` / `→` di scene Pengaturan          |
| Keluar                     | Menu `KELUAR` atau `Esc` di menu utama |

## Struktur Proyek

```
TypingFail/
├── main.py              # Entry point & loop utama
├── requirements.txt
├── assets/              # Gambar keyboard, musik
├── data/                # Teks permainan & multibahasa
└── src/
    ├── audio.py         # Manajemen musik/sfx
    ├── constants.py     # Konstanta global (warna, scene, path)
    ├── game.py          # Logika permainan (ketikan, nyawa, stage)
    ├── keyboard_sprites.py  # Render keyboard virtual
    ├── settings.py      # Pemuatan & penyimpanan pengaturan
    └── ui.py            # Render menu, HUD, game over
```

## Catatan Pengembangan

- Pengaturan disimpan ke `data/settings.json` saat diubah
  (file tersebut di-_ignore_ oleh git).
- Jika lingkungan tidak memiliki device audio, permainan tetap
  berjalan — modul audio menangani `pygame.error` secara aman.

## Lisensi

Proyek pribadi oleh [faizinuha](https://github.com/faizinuha).
