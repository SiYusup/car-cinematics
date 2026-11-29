# TECH_SPEC.md — BMW M5 F90 Car Cinematics

| Field | Nilai |
|---|---|
| Versi | 1.0 |
| Tanggal | 2026-11-29 |
| Source | `.agents/PLANNING.md` (status: disetujui) |
| Status | Siap dieksekusi |
| Output | `output/bmw_m5_cinematic.mp4` + `scenes/bmw_m5_cinematic.blend` |

---

## 1. Tech Stack & Arsitektur Sistem

### 1.1 Tech Stack

| Layer | Technology | Versi | Catatan |
|---|---|---|---|
| DCC utama | Blender | 5.2 | `C:\Program Files\Blender Foundation\Blender 5.2\blender.exe` |
| DCC fallback | Blender | 3.6 | Hanya jika 5.2 error |
| Scripting | Python + `bpy` | 3.14 / 5.2 | Headless via `blender -b -P script.py` |
| Render draft | Eevee Next | 5.2 | 540×960, 32–64 samples |
| Render final | Cycles + OpenImageDenoise | 5.2 | 1080×1920, 64 samples |
| Compositing | Blender Compositor | 5.2 | Glare, vignette, color balance |
| Assembly | FFmpeg | Winget build | PNG sequence → H.264 MP4 |
| Utility gambar | Python + PIL | 12.2.0 | Contact sheet, resize |
| Editing skill | `affaan-m/ecc@video-editing` | — | Opsional, bantu assembly |
| OS | Windows 11 | — | Path absolut di dokumen ini |
| Bahasa dokumen | Bahasa Indonesia | — | Prompt image/video tetap bahasa Inggris |

### 1.2 Arsitektur Alur Produksi

```
reference/ (AI images + video)
        ↓  mapping & constraint (PLANNING.md §1)
.agents/ (planning, prompt, tech spec, bahan)
        ↓
scripts/*.py (bpy: import, build, animate)
        ↓
scenes/*.blend  ← source of truth
        ↓
renders/frame_####.png (312 frame)
        ↓
FFmpeg: video + audio + title
        ↓
output/bmw_m5_cinematic.mp4
```

### 1.3 Struktur Folder Target

```
Car_Cinematics/
├── .agents/                     ← dokumen (sudah ada)
│   ├── AGENTS.md, CHANGELOG.md, PLAN.md, PLANNING.md, BAHAN.md
│   ├── prompts/
│   └── tech-specs/2026/TECH_SPEC.md
├── reference/                   ← aset referensi (READ-ONLY)
├── scripts/                     ← script bpy & utility
│   ├── make_contact_sheets.py   (sudah ada)
│   ├── build_scene.py
│   ├── animate_camera.py
│   └── render_and_export.py
├── assets/
│   ├── models/                  ← M5 F90 (GLB/FBX/OBJ) atau hasil modelling
│   ├── textures/                ← HDRI, floor, paint maps
│   └── audio/                   ← beat + engine rev
├── scenes/
│   └── bmw_m5_cinematic.blend
├── renders/
│   └── frame_0001.png … frame_0312.png
└── output/
    └── bmw_m5_cinematic.mp4
```

### 1.4 Justifikasi

- **Blender 5.2** — Eevee Next lebih cepat untuk iterasi; Cycles untuk kualitas final; kompatibel dengan skill `RobLe3/cc-blender-skill` (Blender 5.x).
- **Eevee untuk draft** — render 8 frame preview jauh lebih cepat daripada Cycles, memungkinkan iterasi lighting.
- **FFmpeg** — sudah terinstall, lebih ringan & stabil daripada video sequencer Blender untuk assembly 312 frame.
- **Script `bpy`** — scene bisa direbuild secara deterministik; mudah revisi kamera tanpa klik manual.

---

## 2. Asset & Data Design

> Menggantikan "Database Design" pada template tech spec software — project ini tidak memakai database, melainkan **aset 3D & file**.

### 2.1 Ringkasan Aset

| Item | Detail |
|---|---|
| Sumber referensi | Google Banana (`reference/Result Google Banana/`) |
| Model 3D | BMW M5 F90 — dibangun manual atau GLB cadangan |
| Format model | `.blend` (canonical), `.glb` (cadangan) |
| Format tekstur | `.png` / `.jpg`, sRGB untuk color, linear untuk data |
| Format audio | `.mp3` / `.wav` 48 kHz stereo |
| Tools migrasi | Script `bpy` + `ffmpeg` (manual, bukan ORM) |

### 2.2 Entity Aset

| Entity | Key Fields | Relasi |
|---|---|---|
| `ASSET_MODEL` | id, name, path, format, source, license, status | → `MATERIAL` (1:N) |
| `MATERIAL` | id, name, type, base_color, roughness, metallic, emissive | ← `ASSET_MODEL`, → `OBJECT` |
| `SHOT` | id, frame_start, frame_end, camera, lens, target, ref_image | → `CAMERA_RIG` |
| `LIGHT` | id, type, position, power, color, role | → `SCENE` |
| `RENDER_JOB` | id, engine, resolution, samples, path, status | → `SHOT` |

### 2.3 Spesifikasi Geometri M5 F90 (CONSTRAINT)

| Dimensi | Nilai |
|---|---|
| Panjang | 4.945 mm |
| Lebar | 1.903 mm |
| Tinggi | 1.473 mm |
| Wheelbase | 2.972 mm |
| Diameter velg | 20 inch |
| Posisi mobil | Origin (0, 0, 0), sumbu panjang di X, depan menghadap +X |
| Skala Blender | 1 unit = 1 meter (body ~4.945 unit) |

> Referensi AI punya proporsi berbeda antar panel — **dimensi di atas yang menang**, referensi AI hanya untuk bentuk & gaya.

### 2.4 Material Library

| ID | Nama | Type | Parameter utama |
|---|---|---|---|
| M-PAINT | Car paint merah | Principled | Base `#8B0000`, Metallic 0.85, Roughness 0.25, Clearcoat 1.0 |
| M-GLASS | Kaca gelap | Principled | Transmission 0.35, Roughness 0.05, Tint hitam |
| M-RUBBER | Ban | Principled | Base `#111111`, Roughness 0.85 |
| M-ALLOY | Velg | Principled | Metallic 1.0, Roughness 0.3 |
| M-CALIPER | Kaliper M biru | Principled | Base biru, Metallic 0.6 |
| M-GRILL | Grille gloss black | Principled | Base `#0A0A0A`, Roughness 0.12 |
| M-LED | LED headlight | Emission | Color putih kebiruan, Strength 3–5 |
| M-TAIL | LED taillight | Emission | Merah, Strength 3 |
| M-FLOOR | Lantai studio | Principled | Base abu-terang, Roughness 0.10, Metallic 0.25 |
| M-BACKDROP | Backdrop hitam | Principled | Base `#050505`, Roughness 0.9 |
| M-PANEL | Panel cahaya | Emission | Putih, Strength 8–15 |

### 2.5 Konvensi Penamaan

```
Object:  M5_Body, M5_Grille, M5_Headlight_L, M5_Wheel_FL, ...
Material: M_<Category>_<Name>   (M_PAINT_Red, M_LED_Head)
Camera:  CAM_S1_Grille, CAM_S4_Hero, ...
Light:   LT_Key, LT_Rim, LT_Strip_L, LT_Accent_Red
Scene:   SC_M5_Cinematic
Collection: COL_Car, COL_Venue, COL_Lights, COL_Cameras, COL_Graphics
```

---

## 3. Scene & Interface Design

### 3.1 Camera Rig

| Parameter | Nilai |
|---|---|
| Sensor | 36 mm (full-frame) |
| DOF | Aktif, fokus ke empty `TARGET_Car` |
| Aperture | f/2.8 (close-up), f/4 (hero) |
| Motion blur | Aktif, shutter 0.5 |
| Interpolasi keyframe | Bezier, handle `AUTO_CLAMPED` |
| Parent | Kamera di-empty rig, target di-empty terpisah |

### 3.2 Shot List Teknis

| Shot | Frame | Durasi | Kamera | Lens | Posisi approx (m) | Target | Ref gambar |
|---|---|---|---|---|---|---|---|
| S1 Grille close | 1–36 | 1.5 s | `CAM_S1_Grille` | 85 mm | (2.6, −1.2, 0.75) | Grille depan | `Car_grille_detail_closeup_2d6b48d2.jpg` |
| S2 Headlight pan | 37–84 | 2.0 s | `CAM_S2_Pan` | 100 mm | (1.8, −2.0, 0.85) | Headlight kiri | `Camera_panning_across_red_car_9a455767.jpg` |
| S3 Light streak | 85–120 | 1.0 s | `CAM_S3_Wipe` | 50 mm | Static | Panel emissive | `Light_streak_transition_shot_a2faaa42.jpg` |
| S4 Hero center | 121–204 | 3.5 s | `CAM_S4_Hero` | 35 mm | (6.5, −4.5, 2.2) | (0, 0, 0.9) | `BMW_M5_center_studio_reveal_4135c62a.jpg` |
| S5 Low tracking | 205–252 | 2.0 s | `CAM_S5_Track` | 50 mm | (3.5, −5.0, 0.55) | (0, 0, 0.8) | `Low_angle_car_tracking_shot_d8313ddd.jpg` |
| S6 Title hero | 253–312 | 2.5 s | `CAM_S6_Title` | 40 mm | (7.0, −5.0, 1.8) | (0, 0, 1.0) | `Car_framed_with_negative_space_239bcc37.jpg` |

> Posisi di atas **perkiraan awal** — wajib dikoreksi setelah preview 8 frame (Gate 3).

### 3.3 Lighting Rig

| ID | Tipe | Posisi (m) | Power | Warna | Peran |
|---|---|---|---|---|---|
| `LT_Key` | Area 8×4 m | (0, −3, 6) | 3000 W | Putih | Refleksi utama di hood |
| `LT_Rim` | Area 6×3 m | (0, 3, 4.5) | 2500 W | Putih | Rim light silhouette |
| `LT_Strip_L` | Area 0.3×5 m | (−3.5, 0, 2.5) | 800 W | Putih | Strip vertikal kiri |
| `LT_Strip_R` | Area 0.3×5 m | (3.5, 0, 2.5) | 800 W | Putih | Strip vertikal kanan |
| `LT_Accent_Red` | Area 2×0.5 m | (1.5, −3, 0.25) | 300 W | Merah | Aksen bawah bumper |
| `M-PANEL` | Emissive plane | Atas/belakang | Strength 8–15 | Putih | Panel terlihat di frame |

Ref: `Venue/Car_studio_lighting_plan_diagram_cea38822.jpg`.

### 3.4 Color Management & Render

| Parameter | Draft | Final |
|---|---|---|
| Engine | Eevee Next | Cycles |
| Resolusi | 540×960 | 1080×1920 |
| Samples | 32–64 TAA | 64 + denoise |
| View transform | AgX | AgX |
| Look | Medium High Contrast | Medium High Contrast |
| Exposure | 0 | 0 |
| Gamma | 1 | 1 |
| Film transparent | Off | Off |
| Output | PNG RGBA 8-bit | PNG RGB 16-bit → MP4 |

### 3.5 Compositor & Grafis

- Glare node (Fog Glow, threshold 1.5, mix −0.85) untuk highlight panel.
- Color Balance: shadow ke cool blue-grey, highlight netral.
- Vignette tipis (Multiply ~0.9 di edge).
- Title card S6: text object "BMW M5" + sub-line "F90 · CINEMATIC", font Montserrat/Arial, ruang kosong atas.

---

## 4. Alur Produksi & Business Rules

### 4.1 Alur Kerja

1. **Setup** — buat folder target, install skill, verifikasi Blender 5.2.
2. **Import & normalisasi** — model M5 (manual/GLB), skala & orientasi sesuai §2.3.
3. **Blockout venue** — cyclorama + floor + panel cahaya (M.6, M.7).
4. **Blockout kamera** — 6 kamera sesuai §3.2, render 8 frame preview.
5. **Detail & material** — grille, headlight, velg, cat, kaca (M.2–M.4).
6. **Lighting final** — rig §3.3, iterasi sampai match `contact_venue.jpg`.
7. **Render & assembly** — 312 frame → ffmpeg + audio + title → MP4.
8. **QA** — bandingkan dengan `reference/ref.mp4`.

### 4.2 Business Rules

- Mobil **selalu di tengah** frame di S4 dan S6.
- Warna mobil **metallic merah** di semua shot (kecuali user ganti).
- **Tidak ada teks** di S1–S5; teks hanya di S6.
- **Tidak ada orang / mobil lain** di frame manapun.
- Kamera S6 **statik** dengan negative space di atas.
- Referensi AI **tidak boleh di-import langsung ke render** — hanya sebagai panduan.
- Setiap gate butuh persetujuan user sebelum lanjut.

### 4.3 Gate & Approval

| Gate | Output | Butuh approval |
|---|---|---|
| G1 | Planning & Tech Spec | ✅ (dokumen ini) |
| G2 | Skill terinstall & bahan siap | ✅ |
| G3 | Blockout + 8 frame preview | ✅ |
| G4 | Detail + lighting preview per shot | ✅ |
| G5 | Final render + MP4 | ✅ |
| G6 | QA vs referensi | ✅ |

### 4.4 Fallback

| Kondisi | Fallback |
|---|---|
| Model GLB gagal di-download | Build proxy mesh via `bpy` (M.1–M.4) |
| Blender 5.2 error | Pakai Blender 3.6 + Eevee legacy |
| GPU tidak ada / render lambat | Draft 540×960, final pakai Cycles CPU + denoise |
| Turntable AI 16:9 | Crop ke 9:16 via ffmpeg |
| Audio berlisensi | Ambil dari `reference/ref.mp4` atau silent + beat sederhana |

---

## 5. Performa, Keamanan & Delivery

### 5.1 Performa

- Draft: Eevee 540×960, sample 32 → target < 2 menit untuk 8 frame.
- Final: Cycles 64 samples + denoise → estimasi 312 frame (bisa berjam-jam tergantung hardware).
- Estimasi storage frame: 312 × ~2–4 MB ≈ **0.6–1.2 GB** (PNG 1080×1920).
- Gunakan `bpy` headless untuk render, hindari UI Lambat.

### 5.2 Keamanan & Lisensi

- `reference/` bersifat read-only — jangan ditimpa.
- Model cadangan: cek lisensi (CC-BY / CC0) sebelum dipakai; catat atribusi di `BAHAN.md`.
- Audio: pakai source bebas royalti atau dari video referensi dengan atribusi.
- Jangan menyimpan kredensial / API key di project.

### 5.3 Delivery

| File | Lokasi |
|---|---|
| Source Blender | `scenes/bmw_m5_cinematic.blend` |
| Frame sequence | `renders/frame_0001.png` … `frame_0312.png` |
| Video final | `output/bmw_m5_cinematic.mp4` (H.264, CRF 18, 24 fps) |
| Dokumen | `.agents/tech-specs/2026/TECH_SPEC.md` |

### 5.4 Development Setup

```bash
# Verifikasi tools
"C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" --version
python --version
ffmpeg -version

# Install skill (lihat BAHAN.md untuk daftar lengkap)
npx skills add roble3/cc-blender-skill -g -y
npx skills add affaan-m/ecc@video-editing -g -y

# Render draft 8 frame
blender -b -P scripts/build_scene.py -- --draft

# Render final (312 frame)
blender -b -P scripts/render_and_export.py -- --final

# Assembly MP4
ffmpeg -framerate 24 -i renders/frame_%04d.png -i assets/audio/beat.mp3 \
  -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -shortest output/bmw_m5_cinematic.mp4
```

---

## Status

Tech spec selesai. Langkah berikutnya: **siapkan bahan** (`.agents/BAHAN.md`), install skill, lalu masuk Gate 3 (blockout + preview).
