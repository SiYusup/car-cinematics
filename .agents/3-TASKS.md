# 3-TASKS.md — Task List Eksekusi: BMW M5 F90 Cinematics

**Dibuat:** 2026-11-29
**Sumber acuan:** `.agents/tech-specs/2026/TECH_SPEC.md`, `.agents/PLANNING.md`, `.agents/BAHAN.md`
**Ditujukan untuk:** AI agent lain (mis. Claude Opus) yang akan melanjutkan implementasi.

---

## HANDOFF — BACA INI DULU

Sebelum mengerjakan task apapun, agent wajib:

1. Baca `.agents/AGENTS.md` (aturan project).
2. Baca `.agents/tech-specs/2026/TECH_SPEC.md` (spesifikasi teknis — **jangan buat tech spec duplikat**).
3. Baca `.agents/BAHAN.md` (checklist bahan & skill).
4. Baca `.agents/PLANNING.md` (inventory aset & planning per model).
5. Baca `.agents/CHANGELOG.md` (riwayat).

**Aturan keras:**
- Komunikasi dalam **Bahasa Indonesia**.
- **Jangan mengubah / menimpa isi `reference/`** tanpa izin user.
- **Jangan lompat gate.** Setiap gate butuh persetujuan user sebelum lanjut.
- Constraint mobil **wajib**: 4.945 × 1.903 × 1.473 m, wheelbase 2.972 m, velg 20" (`TECH_SPEC.md` §2.3).
- Referensi AI **hanya panduan visual**, bukan ukuran absolut.
- Prompt video harus tetap diformat `Frame / Action / Camera / Lighting / Model`.
- Task dengan status `Todo` dikerjakan berurutan berdasarkan dependensi.
- Tandai task selesai dengan mengubah `Status: Todo` → `Status: Done` di file ini, lalu catat di `CHANGELOG.md`.

---

## Ringkasan Task

| Modul | Nama | Task | Gate |
|---|---|---|---|
| 0 | Persiapan & Setup | T-01 … T-08 | Gate 2 |
| 1 | Fondasi Scene | T-09 … T-17 | Gate 3 |
| 2 | Detail Model | T-18 … T-24 | Gate 4 |
| 3 | Animasi Kamera | T-25 … T-30 | Gate 4 |
| 4 | Render & Post | T-31 … T-36 | Gate 5 |
| 5 | Delivery | T-37 … T-38 | Gate 6 |

**Total: 38 task.** Prioritas: High = jalan utama, Mid = penting tapi bisa menyusul, Low = opsional.

---

## MODUL 0 — PERSIAPAN & SETUP (Gate 2)

### T-01 — Verifikasi tools & environment
- **Modul:** 0 · **Prioritas:** High · **Status:** Todo · **Dependensi:** —
- **Estimasi:** 10 menit · **Tanggal:** 2026-11-29
- **File:** —
- **Deskripsi:** Jalankan verifikasi Blender 5.2, Blender 3.6, Python 3.14, PIL, FFmpeg, yt-dlp, Node/npm. Catat versi hasilnya.
- **Acceptance:** Semua tool terdeteksi; versi Blender 5.2 tercatat; tidak ada error path.

### T-02 — Buat struktur folder kerja
- **Modul:** 0 · **Prioritas:** High · **Status:** Todo · **Dependensi:** T-01
- **Estimasi:** 10 menit · **Tanggal:** 2026-11-29
- **File:** `assets/models/`, `assets/textures/`, `assets/audio/`, `scenes/`, `renders/`, `output/`
- **Deskripsi:** Buat 6 folder sesuai `BAHAN.md` §8. Jangan menyentuh `reference/` dan `.agents/`.
- **Acceptance:** Semua folder ada; struktur sesuai `TECH_SPEC.md` §1.3.

### T-03 — Install paket skill Blender utama
- **Modul:** 0 · **Prioritas:** High · **Status:** Todo · **Dependensi:** T-01
- **Estimasi:** 10 menit · **Tanggal:** 2026-11-29
- **File:** —
- **Deskripsi:** Jalankan `npx skills add roble3/cc-blender-skill -g -y` (10 skill Blender 5.x).
- **Acceptance:** `npx skills list` menampilkan `blender-modeling`, `blender-materials`, `blender-lighting`, `blender-cameras`, `blender-animation`, `blender-rendering`, `blender-uv-texturing`, `blender-export`, `blender-pro-workflow`, `text-to-blender`.

### T-04 — Install skill tambahan & verifikasi
- **Modul:** 0 · **Prioritas:** Mid · **Status:** Todo · **Dependensi:** T-03
- **Estimasi:** 10 menit · **Tanggal:** 2026-11-29
- **File:** —
- **Deskripsi:** Install `affaan-m/ecc@video-editing`, `affaan-m/ecc@blender-motion-state-inspection`, `EL4CTEO/blender-skills@blender-core`, `@blender-asset-qa` (command di `BAHAN.md` §2.2). Jangan install skill yang ditandai "hati-hati".
- **Acceptance:** Skill tambahan terdaftar; SKILL.md dibaca; tidak ada skill dari daftar "hati-hati" yang terpasang.

### T-05 — Siapkan model M5 F90 (sumber cadangan)
- **Modul:** 0 · **Prioritas:** High · **Status:** Todo · **Dependensi:** T-02
- **Estimasi:** 30–60 menit · **Tanggal:** 2026-11-29
- **File:** `assets/models/m5_f90.glb` (atau format lain)
- **Deskripsi:** Coba download model dari `getglb.com/vehicles/bmw-m`, Sketchfab "2018 BMW M5 (F90)" (uid `7e76fd2d...`), atau Meshy/Tripo. Cek lisensi & catat atribusi di `BAHAN.md` §4. Validasi: >100k vertex, ada roda + kaca + grille.
- **Acceptance:** File model ada; lisensi tercatat; model bisa di-import Blender tanpa error; skala bisa dinormalisasi ke constraint §2.3.

### T-06 — Fallback: build proxy M5 via bpy
- **Modul:** 0 · **Prioritas:** High (hanya jika T-05 gagal) · **Status:** Todo · **Dependensi:** T-05
- **Estimasi:** 2–4 jam · **Tanggal:** 2026-11-29
- **File:** `assets/models/m5_f90_proxy.blend`
- **Deskripsi:** Jika T-05 gagal / kualitas rendah, build body, grille, headlight, velg, kaca via script `bpy` mengikuti turnaround `reference/Result Google Banana/Car/Model Car/Create_a_professional_automotive_design_3d480c84.jpg`.
- **Acceptance:** Siluet sedan 4-pintu terbaca; 4 roda; constraint dimensi terpenuhi; tidak ada non-manifold.

### T-07 — Siapkan audio + atribusi
- **Modul:** 0 · **Prioritas:** Mid · **Status:** Todo · **Dependensi:** T-02
- **Estimasi:** 20–30 menit · **Tanggal:** 2026-11-29
- **File:** `assets/audio/beat.mp3`, `assets/audio/engine.mp3` (opsional)
- **Deskripsi:** Siapkan beat cinematic 13 detik + engine rev dari source bebas royalti atau ekstrak `reference/ref.mp4`. Isi kolom atribusi di `BAHAN.md` §6.
- **Acceptance:** File audio ada; durasi ~13 detik; lisensi/atribusi tercatat; tidak ada audio berbayar tanpa lisensi.

### T-08 — Siapkan font & aset grafis
- **Modul:** 0 · **Prioritas:** Low · **Status:** Todo · **Dependensi:** T-02
- **Estimasi:** 15 menit · **Tanggal:** 2026-11-29
- **File:** `assets/textures/`, sistem font
- **Deskripsi:** Download/font Montserrat untuk title card; pastikan Arial sebagai fallback. Siapkan badge M5 dari referensi AI jika diperlukan.
- **Acceptance:** Font tersedia & bisa dipakai Blender text object.

> **GATE 2 — Berhenti dan minta persetujuan user** jika T-01…T-08 selesai.

---

## MODUL 1 — FONDASI SCENE (Gate 3)

### T-09 — Script build_scene.py: setup dasar
- **Modul:** 1 · **Prioritas:** High · **Status:** Todo · **Dependensi:** T-02, T-03
- **Estimasi:** 30–45 menit · **Tanggal:** 2026-11-29
- **File:** `scripts/build_scene.py`
- **Deskripsi:** Inisialisasi scene: hapus default cube, set unit metric (1 unit = 1 m), collections `COL_Car`, `COL_Venue`, `COL_Lights`, `COL_Cameras`, `COL_Graphics`, set color management AgX + Medium High Contrast, set frame range 1–312 & fps 24.
- **Acceptance:** Script bisa dijalankan `blender -b -P scripts/build_scene.py -- --draft` tanpa error; scene kosong tapi terstruktur.

### T-10 — Import & normalisasi model
- **Modul:** 1 · **Prioritas:** High · **Status:** Todo · **Dependensi:** T-05 atau T-06, T-09
- **Estimasi:** 30 menit · **Tanggal:** 2026-11-29
- **File:** `scripts/build_scene.py`, `assets/models/`
- **Deskripsi:** Import model, normalisasi skala ke 4.945 m panjang, orientasi sumbu X dengan depan menghadap +X, origin di tengah, apply transform, smooth shading + weighted normal.
- **Acceptance:** Bounding box ≈ 4.945 × 1.903 × 1.473 m; depan menghadap +X; tidak ada transform sisa.

### T-11 — Material library dasar
- **Modul:** 1 · **Prioritas:** High · **Status:** Todo · **Dependensi:** T-09
- **Estimasi:** 45 menit · **Tanggal:** 2026-11-29
- **File:** `scripts/build_scene.py`
- **Deskripsi:** Buat 11 material sesuai `TECH_SPEC.md` §2.4: M-PAINT, M-GLASS, M-RUBBER, M-ALLOY, M-CALIPER, M-GRILL, M-LED, M-TAIL, M-FLOOR, M-BACKDROP, M-PANEL. Assign ke object yang sesuai.
- **Acceptance:** Semua material ada & bernama sesuai konvensi; warna/roughness/emission sesuai tabel; preview merah metalik terbaca.

### T-12 — Venue: cyclorama + lantai + backdrop
- **Modul:** 1 · **Prioritas:** High · **Status:** Todo · **Dependensi:** T-09, T-11
- **Estimasi:** 30 menit · **Tanggal:** 2026-11-29
- **File:** `scripts/build_scene.py`
- **Deskripsi:** Buat lantai abu-terang reflektif (roughness 0.10) + backdrop hitam seamless tanpa horizon hard. Ref: `reference/Result Google Banana/Venue/Empty_car_photography_studio_set_643b8a58.jpg`.
- **Acceptance:** Tidak ada seam terlihat; refleksi mobil terbaca di lantai; background gelap.

### T-13 — Panel cahaya emissive
- **Modul:** 1 · **Prioritas:** High · **Status:** Todo · **Dependensi:** T-12
- **Estimasi:** 20 menit · **Tanggal:** 2026-11-29
- **File:** `scripts/build_scene.py`
- **Deskripsi:** Buat panel emissive putih di atas & belakang + 2 strip vertikal kiri/kanan sesuai lighting plan. Strength 8–15.
- **Acceptance:** Panel terlihat di frame S4/S6; refleksi putih muncul di bodi; tidak overexposed.

### T-14 — Lighting rig
- **Modul:** 1 · **Prioritas:** High · **Status:** Todo · **Dependensi:** T-13
- **Estimasi:** 30 menit · **Tanggal:** 2026-11-29
- **File:** `scripts/build_scene.py`
- **Deskripsi:** Buat 5 lampu sesuai `TECH_SPEC.md` §3.3: LT_Key, LT_Rim, LT_Strip_L, LT_Strip_R, LT_Accent_Red dengan posisi & power persis.
- **Acceptance:** Urutan refleksi di bodi sesuai `reference/Result Google Banana/Venue/Car_studio_lighting_plan_diagram_cea38822.jpg`; rim light memisahkan silhouette dari background.

### T-15 — 6 kamera + empty target
- **Modul:** 1 · **Prioritas:** High · **Status:** Todo · **Dependensi:** T-10, T-14
- **Estimasi:** 45 menit · **Tanggal:** 2026-11-29
- **File:** `scripts/animate_camera.py`
- **Deskripsi:** Buat `CAM_S1_Grille` … `CAM_S6_Title` dengan lens & posisi approx `TECH_SPEC.md` §3.2, empty `TARGET_Car` di (0,0,0.9), aktifkan DOF.
- **Acceptance:** 6 kamera ada & bernama benar; tiap kamera mengarah ke target; lens sesuai tabel.

### T-16 — Render 8 frame draft preview
- **Modul:** 1 · **Prioritas:** High · **Status:** Todo · **Dependensi:** T-15
- **Estimasi:** 15–30 menit · **Tanggal:** 2026-11-29
- **File:** `renders/preview_*.png`
- **Deskripsi:** Render Eevee 540×960, sample 32, 8 frame representatif (1, 60, 120, 150, 180, 220, 270, 300).
- **Acceptance:** 8 file PNG ada; komposisi mobil di tengah terbaca; tidak ada error render.

### T-17 — Review preview & koreksi
- **Modul:** 1 · **Prioritas:** High · **Status:** Todo · **Dependensi:** T-16
- **Estimasi:** 30–60 menit · **Tanggal:** 2026-11-29
- **File:** `scripts/build_scene.py`, `scripts/animate_camera.py`
- **Deskripsi:** Bandingkan preview dengan `reference/contact_venue.jpg`, `contact_shot_composition.jpg`, dan `reference/ref.mp4`. Koreksi posisi kamera, power lampu, material jika perlu.
- **Acceptance:** User menyetujui komposisi & lighting (Gate 3).

> **GATE 3 — Berhenti dan minta persetujuan user.**

---

## MODUL 2 — DETAIL MODEL (Gate 4)

### T-18 — Grille, kidney & emblem
- **Modul:** 2 · **Prioritas:** High · **Status:** Todo · **Dependensi:** T-17
- **Estimasi:** 45–60 menit · **Tanggal:** 2026-11-29
- **File:** `scripts/build_scene.py`
- **Deskripsi:** Detail kidney grille besar + slot vertikal + emblem M5. Material M-GRILL gloss black. Ref: `BMW_M5_front_fascia_design_0d309f88.jpg`, `Macro_close-up_of_grille_emblem_61422ff0.jpg`.
- **Acceptance:** Tajam di close-up S1; tidak ada geometry error.

### T-19 — Headlight + DRL emissive
- **Modul:** 2 · **Prioritas:** High · **Status:** Todo · **Dependensi:** T-18
- **Estimasi:** 45 menit · **Tanggal:** 2026-11-29
- **File:** `scripts/build_scene.py`
- **Deskripsi:** Bentuk headlight slim + LED DRL signature, material M-LED emission 3–5. Ref: `Headlight_LEDs_illuminating_a1ac45a0.jpg`.
- **Acceptance:** DRL menyala di preview S2; refleksi softbox terbaca di lens.

### T-20 — Taillight emissive
- **Modul:** 2 · **Prioritas:** Mid · **Status:** Todo · **Dependensi:** T-19
- **Estimasi:** 30 menit · **Tanggal:** 2026-11-29
- **File:** `scripts/build_scene.py`
- **Deskripsi:** Taillight tipis merah emission + quad exhaust + diffuser. Ref: `BMW_M5_design_reference_sheet_d3f83a27.jpg`.
- **Acceptance:** Merah menyala tipis, tidak berlebihan.

### T-21 — Velg, ban & kaliper biru
- **Modul:** 2 · **Prioritas:** High · **Status:** Todo · **Dependensi:** T-17
- **Estimasi:** 45–60 menit · **Tanggal:** 2026-11-29
- **File:** `scripts/build_scene.py`
- **Deskripsi:** Velg double-spoke 20", ban low-profile, kaliper M biru. 4 roda identik & simetris. Ref: `BMW_M5_design_reference_sheet_710c45e1.jpg`.
- **Acceptance:** 4 roda benar; kaliper menghadap ke luar; velg tidak distort di low-angle S5.

### T-22 — Trim eksterior
- **Modul:** 2 · **Prioritas:** Mid · **Status:** Todo · **Dependensi:** T-21
- **Estimasi:** 30 menit · **Tanggal:** 2026-11-29
- **File:** `scripts/build_scene.py`
- **Deskripsi:** Spion, door handle, side skirt, front splitter, small rear spoiler, badge M. Simetris kiri/kanan.
- **Acceptance:** Tidak ada objek melayang; simetri terjaga.

### T-23 — Interior sederhana (opsional)
- **Modul:** 2 · **Prioritas:** Low · **Status:** Todo · **Dependensi:** T-22
- **Estimasi:** 30–45 menit · **Tanggal:** 2026-11-29
- **File:** `scripts/build_scene.py`
- **Deskripsi:** Dashboard, steering, jok, konsol sederhana. Hanya perlu jika kaca cukup transparan di shot tertentu. Ref: `BMW_M5_interior_design_sheet_80a2956d.jpg`.
- **Acceptance:** Interior tidak kosong saat dilihat melalui kaca; tidak memperlambat render secara signifikan.

### T-24 — QA geometri
- **Modul:** 2 · **Prioritas:** High · **Status:** Todo · **Dependensi:** T-18…T-23
- **Estimasi:** 20 menit · **Tanggal:** 2026-11-29
- **File:** `scripts/build_scene.py`
- **Deskripsi:** Cek bevel, smooth shading, weighted normal, non-manifold, panel gap, saturasi material.
- **Acceptance:** Tidak ada non-manifold; tidak ada faceting; panel gap rapi.

---

## MODUL 3 — ANIMASI KAMERA (Gate 4)

### T-25 — Keyframe S1–S3
- **Modul:** 3 · **Prioritas:** High · **Status:** Todo · **Dependensi:** T-24
- **Estimasi:** 45 menit · **Tanggal:** 2026-11-29
- **File:** `scripts/animate_camera.py`
- **Deskripsi:** S1 frame 1–36 slow push-in ke grille; S2 frame 37–84 pan headlight; S3 frame 85–120 light streak wipe (bisa emissive plane emissive wipe).
- **Acceptance:** Gerak halus, tidak ada jump; durasi sesuai tabel.

### T-26 — Keyframe S4 hero center
- **Modul:** 3 · **Prioritas:** High · **Status:** Todo · **Dependensi:** T-25
- **Estimasi:** 30 menit · **Tanggal:** 2026-11-29
- **File:** `scripts/animate_camera.py`
- **Deskripsi:** Frame 121–204 pull-back + orbit 3/4, mobil tetap center, negative space atas.
- **Acceptance:** Mobil utuh & centered sepanjang shot; orbit lambat & stabil.

### T-27 — Keyframe S5 low tracking
- **Modul:** 3 · **Prioritas:** High · **Status:** Todo · **Dependensi:** T-26
- **Estimasi:** 30 menit · **Tanggal:** 2026-11-29
- **File:** `scripts/animate_camera.py`
- **Deskripsi:** Frame 205–252 dolly rendah menyusuri samping mobil, ketinggian ~bumper.
- **Acceptance:** Refleksi lantai terbaca; tidak ada clip mobil keluar frame.

### T-28 — Keyframe S6 title hero
- **Modul:** 3 · **Prioritas:** High · **Status:** Todo · **Dependensi:** T-27
- **Estimasi:** 30 menit · **Tanggal:** 2026-11-29
- **File:** `scripts/animate_camera.py`
- **Deskripsi:** Frame 253–312 static low-angle wide, mobil di bawah, ruang kosong atas untuk title.
- **Acceptance:** Kamera benar-benar statis; negative space atas cukup untuk teks.

### T-29 — DOF & motion blur
- **Modul:** 3 · **Prioritas:** Mid · **Status:** Todo · **Dependensi:** T-28
- **Estimasi:** 20 menit · **Tanggal:** 2026-11-29
- **File:** `scripts/animate_camera.py`
- **Deskripsi:** Aktifkan DOF (f/2.8 close, f/4 hero) fokus ke `TARGET_Car`; motion blur shutter 0.5.
- **Acceptance:** Background panel blur halus; mobil tetap tajam.

### T-30 — Preview per shot & approval
- **Modul:** 3 · **Prioritas:** High · **Status:** Todo · **Dependensi:** T-29
- **Estimasi:** 30–45 menit · **Tanggal:** 2026-11-29
- **File:** `renders/shot_preview_*.png`
- **Deskripsi:** Render 1 frame per shot (S1–S6), bandingkan dengan `contact_shot_composition.jpg` dan video motion reference 13 detik.
- **Acceptance:** User menyetujui 6 shot (Gate 4).

> **GATE 4 — Berhenti dan minta persetujuan user.**

---

## MODUL 4 — RENDER & POST (Gate 5)

### T-31 — Setting render final
- **Modul:** 4 · **Prioritas:** High · **Status:** Todo · **Dependensi:** T-30
- **Estimasi:** 15 menit · **Tanggal:** 2026-11-29
- **File:** `scripts/render_and_export.py`
- **Deskripsi:** Cycles 64 samples + OpenImageDenoise, 1080×1920, PNG RGB 16-bit, frame 1–312.
- **Acceptance:** Setting sesuai `TECH_SPEC.md` §3.4; path output `renders/frame_####.png`.

### T-32 — Compositor
- **Modul:** 4 · **Prioritas:** Mid · **Status:** Todo · **Dependensi:** T-31
- **Estimasi:** 20 menit · **Tanggal:** 2026-11-29
- **File:** `scripts/render_and_export.py`
- **Deskripsi:** Glare Fog Glow (threshold 1.5, mix −0.85), color balance shadow cool blue-grey, vignette tipis.
- **Acceptance:** Highlight panel bersinar halus; shadow tidak hitam pekat.

### T-33 — Title card S6
- **Modul:** 4 · **Prioritas:** Mid · **Status:** Todo · **Dependensi:** T-32
- **Estimasi:** 15 menit · **Tanggal:** 2026-11-29
- **File:** `scripts/render_and_export.py`
- **Deskripsi:** Text object "BMW M5" + sub-line "F90 · CINEMATIC", font Montserrat/Arial, di negative space S6. Hanya S6.
- **Acceptance:** Teks terbaca, tidak ada teks di S1–S5.

### T-34 — Render 312 frame
- **Modul:** 4 · **Prioritas:** High · **Status:** Todo · **Dependensi:** T-33
- **Estimasi:** 1–4 jam · **Tanggal:** 2026-11-29
- **File:** `renders/frame_0001.png` … `frame_0312.png`
- **Deskripsi:** Jalankan render final headless. Monitor progress & storage (estimasi 0.6–1.2 GB).
- **Acceptance:** 312 file PNG lengkap; tidak ada frame corrupt.

### T-35 — Assembly MP4 + audio + title
- **Modul:** 4 · **Prioritas:** High · **Status:** Todo · **Dependensi:** T-34, T-07
- **Estimasi:** 15–30 menit · **Tanggal:** 2026-11-29
- **File:** `output/bmw_m5_cinematic.mp4`
- **Deskripsi:** ffmpeg -framerate 24 -i renders/frame_%04d.png + audio → H.264 CRF 18, yuv420p, AAC, -shortest. Jika title belum di Blender, tambah drawtext di ffmpeg.
- **Acceptance:** MP4 9:16, 1080×1920, ~13 detik, 24 fps; audio sinkron; bisa diputar.

### T-36 — QA final vs referensi
- **Modul:** 4 · **Prioritas:** High · **Status:** Todo · **Dependensi:** T-35
- **Estimasi:** 30 menit · **Tanggal:** 2026-11-29
- **File:** `output/bmw_m5_cinematic.mp4`
- **Deskripsi:** Bandingkan dengan `reference/ref.mp4` & contact sheet: komposisi, timing, warna, refleksi, transisi, title. Catat deviation.
- **Acceptance:** User menyetujui hasil akhir (Gate 5/6).

---

## MODUL 5 — DELIVERY

### T-37 — Simpan .blend & finalisasi file
- **Modul:** 5 · **Prioritas:** High · **Status:** Todo · **Dependensi:** T-36
- **Estimasi:** 10 menit · **Tanggal:** 2026-11-29
- **File:** `scenes/bmw_m5_cinematic.blend`
- **Deskripsi:** Save file Blender final dengan naming & collection rapi; pastikan semua path relatif; backup `.blend1` tidak berserakan.
- **Acceptance:** `.blend` bisa dibuka ulang; semua object/material ada; render bisa diulang.

### T-38 — Update dokumen & lapor
- **Modul:** 5 · **Prioritas:** Mid · **Status:** Todo · **Dependensi:** T-37
- **Estimasi:** 15 menit · **Tanggal:** 2026-11-29
- **File:** `.agents/3-TASKS.md`, `.agents/CHANGELOG.md`, `.agents/AGENTS.md`
- **Deskripsi:** Tandai semua task `Done`, isi atribusi audio/model di `BAHAN.md`, tambahkan entri CHANGELOG, update status checklist AGENTS.md, lapor hasil ke user.
- **Acceptance:** Semua dokumen sinkron; user menerima ringkasan hasil + path file.

---

## Catatan Eksekusi untuk Agent

- Jika sebuah task gagal, **jangan lanjut** — catat blocker di task bersangkutan dan minta keputusan user.
- Task T-06 hanya dieksekusi jika T-05 gagal atau kualitas model buruk.
- Task T-23 (interior) bisa dilewati jika tidak terlihat di preview.
- Selalu pakai path absolut Windows pada command (`D:\Pribadi\Project\November\Blender\Car_Cinematics`).
- Gunakan `blender -b -P script.py -- --draft` untuk iterasi cepat sebelum final.
- Jangan install skill dari daftar "hati-hati" di `BAHAN.md` §2.3.
