# AGENTS.md — Project Guide: Car Cinematics (BMW M5 F90)

Dibaca oleh agent sebelum mengerjakan apapun di project ini. **Bahasa komunikasi: Bahasa Indonesia.**

---

## 1. Tujuan Project

Membuat video cinematic vertikal **BMW M5 F90 (2018–2023)** berdiri di tengah studio gelap reflektif, menyerupai video referensi RevUp Studio (Mercedes AMG GT Black Series).

| Spesifikasi | Nilai |
|---|---|
| Format | 9:16 vertikal, 1080×1920 |
| Durasi | ±13 detik, 24 fps (~312 frame) |
| Subjek | BMW M5 F90 metallic red, selalu centered |
| Engine | Blender 5.2 (path: `C:\Program Files\Blender Foundation\Blender 5.2\blender.exe`) |
| Output akhir | `output/bmw_m5_cinematic.mp4` + `.blend` |

---

## 2. Peta Folder

```
.agents/                    ← semua dokumen agent & perencanaan
├── AGENTS.md               ← file ini
├── CHANGELOG.md            ← riwayat perubahan dokumen/project
├── PLAN.md                 ← rencana awal (high-level)
├── PLANNING.md             ← production planning lengkap (per model, shot, bahan, skill)
├── BAHAN.md                ← checklist bahan & skill (Gate 2)
├── 3-TASKS.md              ← 38 task atomik untuk AI agent lain (Claude Opus)
├── prompts/
│   ├── PROMPT.md           ← 14 prompt gambar (turnaround, venue, material, grafis)
│   ├── VIDEO_PROMPT.md     ← 6 prompt video cinematic (Frame/Action/Camera/Lighting/Model)
│   └── TURNTABLE_PROMPT.md ← 3 prompt turntable + venue (file terpisah)
└── tech-specs/2026/
    └── TECH_SPEC.md        ← tech spec produksi (sudah dibuat)
reference/                  ← aset referensi Google Banana + video referensi (JANGAN diubah)
scripts/                    ← script utility (make_contact_sheets.py)
assets/                     ← BELUM ada: models/, textures/, audio/
scenes/, renders/, output/  ← BELUM ada: hasil kerja Blender
```

---

## 3. Aturan Penting

1. **Jangan pernah menimpa atau mengubah isi `reference/`** tanpa izin user. Folder itu berisi hasil generate Google Banana yang sudah disetujui.
2. **Tech Spec sudah dibuat** di `.agents/tech-specs/2026/TECH_SPEC.md`. Ikuti spesifikasinya (dimensi, shot list, render settings) — jangan membuat file tech spec duplikat.
3. **Satukan constraint ukuran mobil.** Referensi AI punya proporsi tidak konsisten antar panel — selalu pakai dimensi nyata F90:
   - Panjang 4.945 mm · Lebar 1.903 mm · Tinggi 1.473 mm · Wheelbase 2.972 mm · Velg 20"
4. **Format prompt video harus persis:**
   ```
   Frame X: <Judul>
   Action: ...
   Camera: ...
   Lighting: ...
   Model :@BMW M5 2018 - 2026
   ```
   Jangan menggabungkan prompt turntable ke `VIDEO_PROMPT.md` — sudah dipisah ke `TURNTABLE_PROMPT.md` sesuai permintaan user.
5. **Prompt ditulis dalam bahasa Inggris**, penjelasan/ catatan dalam bahasa Indonesia.
6. **Gunakan skill yang sudah direkomendasikan** di `PLANNING.md` §5 sebelum modelling/rendering (terutama `roble3/cc-blender-skill`).
7. **Workflow bertahap** — tunggu Persetujuan user di setiap gate (lihat `PLANNING.md` §6). Jangan langsung render final.
8. **Draft dulu dengan Eevee 540×960**, baru final 1080×1920.
9. Semua script utility diletakkan di `scripts/`, bukan di root.

---

## 4. Status Saat Ini

- [x] Video referensi diunduh & dianalisis (`reference/ref.mp4`, `ref-ezgif-split/`, `contact.jpg`)
- [x] Prompt gambar dibuat (`.agents/prompts/PROMPT.md`)
- [x] Prompt video 6 shot dibuat (`.agents/prompts/VIDEO_PROMPT.md`)
- [x] Prompt turntable dipisah (`.agents/prompts/TURNTABLE_PROMPT.md`)
- [x] Aset Google Banana tersedia & dipetakan di `.agents/PLANNING.md` §1
- [x] Skill dicari via `@find-skills` & diverifikasi di `.agents/PLANNING.md` §5
- [x] Dokumen dipindah ke `.agents/`; `AGENTS.md` & `CHANGELOG.md` dibuat
- [x] **Tech Spec dibuat** (`.agents/tech-specs/2026/TECH_SPEC.md`)
- [x] Checklist bahan dibuat (`.agents/BAHAN.md`)
- [x] Task list dibuat (`.agents/3-TASKS.md`) — 38 task atomik untuk AI agent lain
- [ ] Install skill Blender
- [ ] Siapkan folder `assets/`, `scenes/`, `renders/`, `output/`
- [ ] Blockout body + venue di Blender
- [ ] Preview → final render → MP4

---

## 5. Aset Referensi Kunci

| Kebutuhan | File |
|---|---|
| Turnaround 6-view | `reference/Result Google Banana/Car/Model Car/Create_a_professional_automotive_design_3d480c84.jpg` |
| Grille / headlight | `.../Car/BMW_M5_front_fascia_design_0d309f88.jpg` |
| Velg & brake | `.../Car/BMW_M5_design_reference_sheet_710c45e1.jpg` |
| Lighting rig | `.../Venue/Car_studio_lighting_plan_diagram_cea38822.jpg` |
| Studio kosong | `.../Venue/Empty_car_photography_studio_set_643b8a58.jpg` |
| Motion reference 13 s | `.../Video/Car_commercial_production_prompt._64a425ee.mp4` |
| Turntable reference 6 s | `.../Video/Car_rotating_in_studio_venue_c114821b.mp4` (16:9 → crop 9:16) |

Contact sheet: `reference/contact_car.jpg`, `contact_venue.jpg`, `contact_shot_composition.jpg`.

---

## 6. Skill yang Direkomendasikan (ringkas)

Lihat detail lengkap + install command di `PLANNING.md` §5.

```bash
# Paket utama Blender (10 skill)
npx skills add roble3/cc-blender-skill -g -y

# Tambahan
npx skills add affaan-m/ecc@video-editing -g -y
npx skills add affaan-m/ecc@blender-motion-state-inspection -g -y
npx skills add EL4CTEO/blender-skills@blender-core -g -y
```

---

## 7. Riwayat

Lihat `CHANGELOG.md`.
