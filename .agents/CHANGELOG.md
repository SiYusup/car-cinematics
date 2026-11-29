# CHANGELOG

Semua perubahan signifikan pada dokumen perencanaan & struktur project dicatat di sini.
Format mengikuti [Keep a Changelog](https://keepachangelog.com/id/1.1.0/).

---

## [Unreleased]

### Direncanakan
- Eksekusi task T-01 … T-38 dari `.agents/3-TASKS.md` (6 gate, butuh approval tiap gate).
- Install skill Blender & video editing sesuai `BAHAN.md` §2.
- Siapkan folder kerja & aset sesuai `BAHAN.md` §4–8.
- Blockout mobil + venue di Blender 5.2.
- Render preview → final → assembly MP4.

---

## [2026-11-29] — Tech Spec & Checklist Bahan

### Added
- `.agents/3-TASKS.md` — task list eksekusi untuk AI agent lain (mis. Claude Opus): 38 task atomik dalam 6 modul (Setup, Fondasi Scene, Detail Model, Animasi Kamera, Render & Post, Delivery). Tiap task memuat ID, judul, deskripsi, modul, prioritas, status, dependensi, tanggal, estimasi, file yang diubah, dan acceptance criteria. Ada bagian HANDOFF berisi aturan keras & urutan baca dokumen.
- `.agents/tech-specs/2026/TECH_SPEC.md` — spesifikasi produksi 5 bagian:
  1. Tech stack & arsitektur alur (Blender 5.2, Eevee draft, Cycles final, FFmpeg)
  2. Asset & data design (entity aset, constraint dimensi F90, material library, naming)
  3. Scene & interface design (camera rig, shot list teknis S1–S6, lighting rig, color management)
  4. Alur produksi & business rules (8 langkah, 6 gate, fallback)
  5. Performa, keamanan & delivery (estimasi storage, setup command, ffmpeg assembly)
- `.agents/BAHAN.md` — checklist persiapan: software, skill (`npx skills add`), aset referensi, model 3D + sumber cadangan, tekstur/HDRI, audio, font, folder kerja, estimasi storage & waktu, syarat Gate 2.

### Changed
- `.agents/AGENTS.md` — peta folder diperbarui (ada `BAHAN.md` & `TECH_SPEC.md`); aturan tech spec diubah dari "belum dibuat" menjadi "sudah dibuat, ikuti spesifikasinya"; status checklist diperbarui.
- `.agents/CHANGELOG.md` — bagian "Direncanakan" disesuaikan (tech spec tidak lagi ditunda).

### Notes
- Tech spec menggantikan bagian "Database Design" template dengan "Asset & Data Design" karena project ini berbasis file/aset 3D, bukan database.

---

## [2026-11-29] — Fase Perencanaan

### Added
- `PLAN.md` — rencana awal: target video, analisis referensi, strategi aset, shot list 7 shot, render & risiko.
- `PROMPT.md` — 14 prompt gambar untuk Google Banana:
  - Turnaround & model sheet (5)
  - Design tempat / studio venue (3)
  - Lighting & material (3)
  - Shot composition & grafis (3)
- `VIDEO_PROMPT.md` — 6 prompt video cinematic dengan format `Frame / Action / Camera / Lighting / Model`.
- `TURNTABLE_PROMPT.md` — 3 prompt terpisah untuk mobil berputar lambat 360° + venue establishing shot.
- `PLANNING.md` — production planning lengkap: inventory aset, planning per model (M.1–M.9), shot plan (S1–S6), checklist bahan, rekomendasi skill hasil `@find-skills`, gate kerja, risiko.
- `scripts/make_contact_sheets.py` — utility membuat contact sheet dari hasil generate Google Banana.
- `reference/contact_car.jpg`, `contact_venue.jpg`, `contact_shot_composition.jpg` — contact sheet hasil utility.
- `.agents/AGENTS.md` — panduan kerja agent untuk project ini.
- `.agents/CHANGELOG.md` — file ini.

### Changed
- Prompt turntable awalnya ditambahkan ke `VIDEO_PROMPT.md`, lalu **dipisah** ke `TURNTABLE_PROMPT.md` sesuai permintaan user; `VIDEO_PROMPT.md` dikembalikan ke 6 shot semula.
- Seluruh dokumen perencanaan (`PLAN.md`, `PLANNING.md`) dan prompt dipindahkan ke dalam `.agents/` (prompt ke `.agents/prompts/`) untuk kerapian struktur.

### Verified
- Video referensi RevUp Studio diunduh: `reference/ref.mp4` (9:16, 13 s) + 67 frame di `ref-ezgif-split/`.
- Aset Google Banana tersedia: 9 gambar `Car/`, 10 `Venue/`, 25 `Shot Composition/`, 2 video.
- Video motion reference: 360×640, 13 s, 24 fps (9:16); turntable 640×360, 6 s (16:9 — perlu crop).
- Skill dicari via `npx skills find` dan diverifikasi install count + GitHub stars:
  - `roble3/cc-blender-skill` (⭐198, MIT) — 10 skill Blender 2.4K–5.1K installs.
  - `affaan-m/ecc` (⭐312K) — `video-editing` 19.9K, `blender-motion-state-inspection` 9.6K installs.
  - `EL4CTEO/blender-skills` (⭐3.070) — `blender-core` 1.7K, `blender-asset-qa` 1.4K installs.
- Blender 5.2 & 3.6 terdeteksi terinstall; Python 3.14 + PIL 12.2.0; FFmpeg; yt-dlp.

### Notes
- Referensi AI memiliki proporsi mobil yang berbeda antar panel → planning memakai dimensi nyata BMW M5 F90 sebagai constraint.
- Belum ada model 3D M5 yang di-download; strategi cadangan tercantum di `PLANNING.md` §4.
