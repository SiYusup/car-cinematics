# PLANNING.md — Production Planning: BMW M5 F90 Cinematics di Blender

**Status:** Reference assets dari Google Banana sudah tersedia di `reference/`. Planning ini jadi jembatan sebelum Anda membuat **Tech Spec** dan menyiapkan bahan/skill.

**Target akhir:** Video cinematic vertikal 9:16, ±13 detik @ 24fps, BMW M5 F90 merah di tengah studio gelap reflektif — dibangun di Blender 5.2.

---

## 0. Ringkasan Alur

```
Reference AI (sudah ada)
   ↓  mapping & validasi
Planning per model (file ini)
   ↓  Anda setujui
Tech Spec + bahan & skill
   ↓
Build di Blender → preview → render → edit MP4
```

---

## 1. Inventory Aset Referensi yang Sudah Ada

Lokasi: `reference/Result Google Banana/`

### 1.1 Car — model & detail
| File | Dipakai untuk |
|---|---|
| `Car\Model Car\Create_a_professional_automotive_design_3d480c84.jpg` | **Turnaround 6 view** (depan, 3/4 depan, samping, belakang, 3/4 belakang, atas) — pattern utama modelling |
| `Car\BMW_M5_design_reference_sheet_e6a632d6.jpg` | Depan + belakang + side profile |
| `Car\BMW_M5_design_reference_sheet_d3f83a27.jpg` | Rear 3/4, taillight, side profile |
| `Car\BMW_M5_front_design_sheet_33ccaf80.jpg` | Depan, headlight, bumper bawah |
| `Car\BMW_M5_front_fascia_design_0d309f88.jpg` | Grille + headlight + air intake |
| `Car\BMW_M5_design_reference_sheet_710c45e1.jpg` | Wheel, kaliper biru, mirror, door handle |
| `Car\BMW_M5_technical_design_sheet_2cbd791a.jpg` | Rim, ban, mirror, handle |
| `Car\BMW_M5_interior_design_sheet_80a2956d.jpg` | Kokpit, jok, konsol |
| `Car\BMW_M5_interior_design_sheet_afa3dbbf.jpg` | Kokpit, konsol, jok (alternatif) |

### 1.2 Venue — tempat & pencahayaan
| File | Dipakai untuk |
|---|---|
| `Venue\Empty_automotive_photography_stu._9b25d5a8.jpg` | Studio kosong, panel cahaya atas |
| `Venue\Empty_car_photography_studio_set_643b8a58.jpg` | Studio kosong versi lain |
| `Venue\Car_studio_lighting_plan_diagram_cea38822.jpg` | **Lighting rig plan** (top-down) |
| `Venue\Lighting_plan_diagram_for_car_b8a5dd6e.jpg` | Lighting rig plan alternatif |
| `Venue\Create_material_reference_sheet_._19ec49a0.jpg` | Material lantai / backdrop / panel |
| `Venue\Create_material_reference_sheet_._d958b80b.jpg` | Material sheet alternatif |
| `Venue\Automotive_paint_finish_swatch_s._bee6ef03.jpg` | 5 pilihan cat (merah, hitam, biru, silver, putih) |
| `Venue\Glossy_car_paint_light_reflections_870dec71.jpg` | Referensi refleksi cat |
| `Venue\Red_sports_sedan_in_studio_7a6cee8b.jpg` | Mood akhir (mobil di studio) |
| `Venue\Red_sports_sedan_in_studio_a5ca7fe2.jpg` | Mood akhir alternatif |

### 1.3 Shot Composition — 25 gambar (S1–S6)
Sudah mencakup: macro grille, headlight menyala, light streak transition, center studio reveal, low angle tracking, negative space title, dll. Contact sheet: `reference/contact_shot_composition.jpg`.

### 1.4 Video — motion reference
| File | Spesifikasi | Dipakai untuk |
|---|---|---|
| `Video\Car_commercial_production_prompt._64a425ee.mp4` | **360×640, 13 s, 24 fps (9:16)** | Motion reference utama — urutan shot & timing |
| `Video\Car_rotating_in_studio_venue_c114821b.mp4` | 640×360, 6 s, 24 fps (16:9) | Referensi rotasi turntable. **Perlu crop 9:16 atau regenerate** |
| `reference\ref.mp4` + `reference\ref-ezgif-split\` (67 frame) | Video referensi asli RevUp Studio | Timing & gaya cut |

> Contact sheet ringkas: `reference/contact_car.jpg`, `contact_venue.jpg`, `contact_shot_composition.jpg` (dibuat via `scripts/make_contact_sheets.py`).

---

## 2. Planning per Model / Aset

> **Konsistensi penting:** gambar AI punya proporsi yang berbeda-beda antar panel. **Pilih satu view kanonik** (turnaround baris atas) lalu paksa ukuran nyata F90:
> Panjang 4.945 mm · Lebar 1.903 mm · Tinggi 1.473 mm · Wheelbase 2.972 mm · Velg 20".
> Referensi AI dipakai untuk **bentuk & gaya**, bukan sebagai ukuran absolut.

### M.1 — Body Mobil (Eksterior) `PRIORITAS: TINGGI`
- **Ref:** turnaround 6-view, `BMW_M5_design_reference_sheet_e6a632d6.jpg`
- **Bentuk:** sedan 4-pintu rendah & lebar, hood panjang, atap melengkung, wheel arch melebar, spoiler kecil, diffuser + quad exhaust.
- **Langkah Blender:** blockout box → curve/profile samping → subdivide + bevel → panel gap → smooth shading + weighted normal.
- **Material:** car paint metallic merah, clearcoat, roughness ~0.25.
- **QA:** siluet samping match; jarak roda & ride height benar; tidak ada non-manifold.

### M.2 — Grille, Headlight, Taillight `PRIORITAS: TINGGI`
- **Ref:** `BMW_M5_front_fascia_design_0d309f88.jpg`, `Macro_close-up_of_grille_emblem_61422ff0.jpg`, `Headlight_LEDs_illuminating_a1ac45a0.jpg`
- **Bentuk:** kidney grille besar, LED tipis dengan DRL signature, taillight tipis.
- **Material:** grille gloss black, lens kaca transparan + emissive LED.
- **QA:** Tajam di close-up frame 1–2; refleksi softbox terbaca.

### M.3 — Velg, Ban, Brake `PRIORITAS: TINGGI`
- **Ref:** `BMW_M5_design_reference_sheet_710c45e1.jpg`, `BMW_M5_technical_design_sheet_2cbd791a.jpg`
- **Bentuk:** velg double-spoke, ban low-profile, kaliper biru M.
- **Material:** alloy brushed, rubber matte, caliper biru metalik.
- **QA:** 4 roda identik; rotasi benar; kaliper menghadap ke luar.

### M.4 — Detail Trim (spion, handle, badge, side skirt, splitter) `PRIORITAS: MEDIUM`
- **Ref:** technical sheet + front sheet.
- **Material:** gloss black + chrome + badge M.
- **QA:** tidak melayang; simetris kiri/kanan.

### M.5 — Interior / Kokpit `PRIORITAS: RENDAH`
- **Ref:** 2 interior sheet.
- **Catatan:** hanya perlu kalau ada shot melalui kaca. Bisa dibuat sederhana (dashboard + jok + steering) karena kaca gelap & fokus ke eksterior.

### M.6 — Studio Venue / Cyclorama `PRIORITAS: TINGGI`
- **Ref:** 2 empty studio + 2 lighting plan.
- **Bentuk:** dinding hitam seamless + lantai abu-terang mengkilap, tanpa seam terlihat.
- **Material:** floor roughness rendah (~0.08–0.15), backdrop matte hitam.
- **QA:** tidak ada horizon hard; refleksi mobil terbaca di lantai.

### M.7 — Panel Cahaya & Rig `PRIORITAS: TINGGI`
- **Ref:** `Car_studio_lighting_plan_diagram_cea38822.jpg`
- **Bentuk:** panel emissive putih besar di atas/belakang, strip light vertikal kiri-kanan, aksen merah rendah.
- **QA:** urutan refleksi di bodi sesuai referensi; tidak ada overexposure berlebih.

### M.8 — Motion Reference (AI Video) `PRIORITAS: MEDIUM`
- **Ref:** 2 mp4 + 67 frame referensi.
- **Langkah Blender:** pakai sebagai referensiTiming saat keyframe kamera; tidak di-import ke render.
- **QA:** timing shot S1–S6 sesuai video 13 detik.

### M.9 — Title Card / Grafis `PRIORITAS: RENDAH`
- Teks "BMW M5 / F90 · CINEMATIC" — ditambahkan di editing (ffmpeg drawtext atau text object Blender) pada ruang kosong shot S6.

---

## 3. Planning Video / Shot (Blender)

| Shot | Frame | Durasi | Ref gambar | Kamera Blender | Catatan |
|---|---|---|---|---|---|
| S1 Grille close | 1–36 | 1.5 s | `Car_grille_detail_closeup_2d6b48d2.jpg` | Close, low angle, slow dolly-in | DOF dangkal |
| S2 Headlight pan | 37–84 | 2 s | `Camera_panning_across_red_car_9a455767.jpg` | Macro tracking horizontal | Refleksi bergerak |
| S3 Light streak | 85–120 | 1 s | `Light_streak_transition_shot_a2faaa42.jpg` | Static + emissive wipe | Bisa di-inline di edit |
| S4 Hero center | 121–204 | 3.5 s | `BMW_M5_center_studio_reveal_4135c62a.jpg` | Pull-back + orbit 3/4 | **Shot utama** |
| S5 Low tracking | 205–252 | 2 s | `Low_angle_car_tracking_shot_d8313ddd.jpg` | Low dolly samping | Refleksi lantai |
| S6 Title hero | 253–312 | 2.5 s | `Car_framed_with_negative_space_239bcc37.jpg` | Static low wide | Ruang kosong atas |

**Turntable (opsional, sebelum build):** 360° 6 detik, kamera statis — pakai `Car_rotating_in_studio_venue_c114821b.mp4` (crop ke 9:16).

---

## 4. Bahan-bahan yang Perlu Disiapkan

### Software & Tools
| Item | Status | Catatan |
|---|---|---|
| Blender 5.2 | ✅ Terinstall (`C:\Program Files\Blender Foundation\Blender 5.2\blender.exe`) | Pakai yang 5.2 |
| Python 3.14 + PIL | ✅ Terinstall | Untuk contact sheet & scripting |
| FFmpeg | ✅ Terinstall | Assemble MP4, crop, drawtext |
| yt-dlp | ✅ Terinstall | Download referensi tambahan |
| Google Banana / Gemini | ✅ Dipakai | Generate referensi (sudah jadi) |

### Aset & Materi
- [x] Turnaround sheet + detail sheets (folder `Car/`)
- [x] Studio & lighting plan (folder `Venue/`)
- [x] Shot composition 25 gambar
- [x] 2 video AI + 67 frame referensi
- [ ] **Model M5 alternatif (GH/GLB)** — sebagai cadangan kalau hasil modelling manual kurang bagus (target: `assets/models/`)
- [ ] HDRI studio (opsional, untuk world lighting)
- [ ] Audio beat/engine rev bebas royalti (atau ambil dari `ref.mp4`)
- [ ] Font untuk title card (mis. Arial / Montserrat)

### Folder kerja yang perlu dibuat
```
assets/models/  assets/textures/  assets/audio/  scenes/  renders/  output/  scripts/
```
(Sebagian sudah ada: `reference/`, `scripts/`.)

---

## 5. Skill dari `@find-skills` — Siap Dipasang

Saya sudah cari via `npx skills find` dan verifikasi install count + GitHub stars per **29 Nov 2026**.

### 5.1 Prioritas UTAMA — Blender (repo `RobLe3/cc-blender-skill`, ⭐198, MIT, update Okt 2026)
Repo ini punya 10 skill chain-loadable untuk Blender 5.x. Direkomendasikan install **sekaligus**:

```bash
npx skills add roble3/cc-blender-skill -g -y
```

| Skill | Installs | Fungsi di project ini |
|---|---|---|
| `blender-modeling` | 5.1K | Membangun body, grille, velg (M.1–M.4) |
| `blender-materials` | 3.9K | Cat metalik, kaca, rubber, chrome |
| `blender-lighting` | 2.8K | Panel softbox & rig studio (M.7) |
| `blender-cameras` | 2.5K | Keyframe kamera S1–S6 |
| `blender-animation` | 3.1K | Gerak kamera & turntable |
| `blender-rendering` | 3K | Eevee draft / Cycles final |
| `blender-uv-texturing` | 2.4K | UV & texture detail |
| `blender-export` | 3.2K | Export GLB / render output |
| `blender-pro-workflow` | 2.8K | Struktur scene & naming |
| `text-to-blender` | 2.5K | Prompt → scene blocking awal |

### 5.2 Prioritas TAMBAHAN
| Skill | Installs | Repo (stars) | Install | Fungsi |
|---|---|---|---|---|
| `affaan-m/ecc@blender-motion-state-inspection` | 9.6K | affaan-m/ECC (⭐312K) | `npx skills add affaan-m/ecc@blender-motion-state-inspection -g -y` | QA keyframe/gerak kamera |
| `affaan-m/ecc@video-editing` | 19.9K | affaan-m/ECC (⭐312K) | `npx skills add affaan-m/ecc@video-editing -g -y` | Editing & assembly MP4 |
| `EL4CTEO/blender-skills@blender-core` | 1.7K | EL4CTEO/blender-skills (⭐3.070) | `npx skills add EL4CTEO/blender-skills@blender-core -g -y` | Workflow Blender 5.3 (modeling, UV, PBR, QA) |
| `EL4CTEO/blender-skills@blender-asset-qa` | 1.4K | sama | `npx skills add EL4CTEO/blender-skills@blender-asset-qa -g -y` | Cek kualitas aset |
| `vladmdgolam/agent-skills@blender-mcp` | 2.8K | — | `npx skills add vladmdgolam/agent-skills@blender-mcp -g -y` | Kontrol Blender langsung via MCP (opsional) |

### 5.3 Hati-hati / opsional
- `proyecto26/blender-ai-plugin@vehicle-artist` — hanya **22 installs**, repo kecil → belum saya rekomendasikan.
- `cecil-ia-labs/ffmpeg-dev@ffmpeg-video-editing` — 16 installs → lebih aman pakai skill `affaan-m/ecc@video-editing` atau ffmpeg langsung (sudah terinstall).

> Verifikasi: install count dari skills.sh; stars dari GitHub API per 29 Nov 2026. Skill dengan <100 installs saya tandai hati-hati sesuai panduan `find-skills`.

---

## 6. Alur Kerja & Gate

1. **Gate 1 — Planning:** Anda setujui `PLANNING.md` ini.
2. **Gate 2 — Tech Spec + Bahan:** Buat `TECH_SPEC.md` + checklist bahan; install skill di §5.
3. **Gate 3 — Blockout:** Body + venue + kamera kasar; render preview 8 frame.
4. **Gate 4 — Detail:** Grille/headlight/velg + material + lighting; preview tiap shot.
5. **Gate 5 — Final:** Render 312 frame → ffmpeg MP4 + audio + title.
6. **Gate 6 — QA:** Bandingkan dengan `ref.mp4` & contact sheet; revisi bila perlu.

---

## 7. Risiko & Mitigasi

| Risiko | Mitigasi |
|---|---|
| Proporsi mobil beda-beda antar panel AI | Pakai ukuran F90 nyata sebagai constraint; satu view kanonik |
| Referensi AI lebih mirip sedan umum, bukan M5 asli | Pakai sebagai style guide; tambahkan model GLB cadangan |
| Video turntable AI kebentuk 16:9 | Crop ke 9:16 atau regenerate |
| Render lama / tanpa GPU | Draft Eevee 540×960 dulu, baru final 1080×1920 |
| Skill Blender tidak kompatibel dengan Blender 5.2 | Cek versi di README skill; pakai `blender-core` (5.3) sebagai fallback |

---

## 8. Langkah Berikutnya

Setelah planning ini disetujui, saya bisa bantu:
1. Buat **Tech Spec** berisi struktur scene, spesifikasi material, shot list teknis, dan render settings.
2. Buat **checklist bahan** final (termasuk download model cadangan & audio).
3. Install skill di §5 (tinggal bilang mau yang mana).
4. Lanjut ke script Blender untuk blockout awal.

**Status: MENUNGGU PERSETUJUAN PLANNING.**
