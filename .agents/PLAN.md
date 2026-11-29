# PLAN — BMW M5 F90 Car Cinematics

## 1. Tujuan
Membuat video cinematic vertikal **BMW M5 (F90, 2018–2023)** sebagai subjek utama di tengah frame, dengan gaya menyerupai video referensi (RevUp Studio — Mercedes AMG GT Black Series).

| Item | Spesifikasi |
|---|---|
| Subjek | BMW M5 F90, hero shot di tengah frame |
| Format | 9:16 vertikal, 1080 × 1920 |
| Durasi | ±13 detik @ 24 fps (~312 frame) |
| Gaya | Studio gelap, lantai terang reflektif, pencahayaan dramatis, high-contrast, glossy |
| Engine | Blender 5.2 (Eevee for speed / Cycles for quality) |
| Output | `output/bmw_m5_cinematic.mp4` + file `.blend` |

---

## 2. Analisis Video Referensi
Dari ekstraksi frame (`reference/contact.jpg`):

- **Awal (0–3.5 s):** extreme close-up grille depan & headlight, kamera bergerak pelan, refleksi tajam.
- **Transisi (3.5–5 s):** tipografi/glitch wipe hitam-putih, jeda singkat.
- **Tengah (5–10.5 s):** mobil **utuh di tengah**, kamera pull-back + orbit 3/4, panel cahaya putih besar di belakang/atas, lantai abu-terang memantulkan cahaya.
- **Akhir (10.5–13 s):** close-up headlight → taillight → grille/emblem, ditutup hero shot dengan text overlay.
- **Karakter visual:** kontras tinggi, bloom tipis, bokeh background, aksen merah menyala, grading dingin pada shadow.

---

## 3. Strategi Aset (BMW M5 F90)
Prioritas sumber model 3D (format GLB/FBX/OBJ):

1. `getglb.com/vehicles/bmw-m` — GLB ~640k vertex (paling menjanjikan).
2. Sketchfab CC-BY: "2018 BMW M5 (F90)" (uid `7e76fd2d8b6d4d29b3da2b87936f826d`) / "2018 BMW M5" (`a0ab375...`).
3. Meshy / Tripo free-tag gallery, Free3D, CGTrader free section.
4. **Fallback:** build styled F90 proxy mesh via Blender Python (body, hood, grille, headlights, wheels, cabin) — hasil lebih sederhana tapi tetap controllable.

Kriteria pilih: wheel 4 + kaca + detail grille/headlight, skala realistis (~4.9 m), uv/texture lengkap.

Struktur folder:
```
assets/models/     → model mentah (glb/fbx/obj + texture)
assets/textures/   → HDRI, floor texture, extra maps
reference/         → video referensi + contact sheet
scenes/            → file .blend
renders/           → frame render / preview
output/            → video final mp4
scripts/           → Python Blender automation
```

---

## 4. Desain Scene Blender
- **Environment:** cyclorama — background hitam + lantai abu-terang glossy; 3–4 panel cahaya.putih besar (emissive planes) sebagai sumber refleksi bodi.
- **Material mobil:** car paint metallic (pilih merah/oranye seperti referensi atau BMW Marina Bay Blue), clearcoat, kaca gelap, chrome/grille hitam, rim alloy, ban matte.
- **Lighting:** key area light besar di atas depan, rim light di belakang, strip light samping, aksen merah lembut. World gelap + HDRI studio intensitas rendah.
- **Camera:** 1 kamera dengan keyframe (position + rotation + lens/focal length), tracking ke empties pada mobil; DOF fokus ke mobil, bokeh panel cahaya.
- **Post:** Eevee bloom/glare, color management AgX/Standard + contrast, vignette halus, film grain tipis (opsional).

---

## 5. Shot List / Timeline (24 fps)
| Frame | Time | Shot | Kamera |
|---|---|---|---|
| 1–36 | 0.0–1.5 s | Grille & headlight extreme close-up | Very close, low angle, slow push-in |
| 37–84 | 1.5–3.5 s | Headlight → fender pan | Macro tracking along body line |
| 85–120 | 3.5–5.0 s | Transition wipe (light streak → hitam) | Cut + emissive wipe |
| 121–204 | 5.0–8.5 s | **Hero: mobil utuh di tengah** | Pull-back ke 3/4, orbit lambat |
| 205–252 | 8.5–10.5 s | Side profile / low front angle | Low dolly, reflections di lantai |
| 253–288 | 10.5–12.0 s | Headlight + taillight detail | Quick macro cuts |
| 289–312 | 12.0–13.0 s | Final hero + text "BMW M5" | pulled-back center, fade out |

---

## 6. Render & Post-Production
- Resolusi 1080×1920, 24 fps, Eevee (sample 64–128) untuk draft; Cycles (64 samples + denoise) untuk final jika waktu memungkinkan.
- Render frame sequence PNG → assemble via ffmpeg → H.264 MP4, CRF 18.
- Audio: beat cinematic / engine rev (dari referensi atau source bebas royalti), sinkron dengan transisi.
- Text overlay: "BMW M5" + kecil "F90 • CINEMATIC" di shot terakhir (Blender text object atau ffmpeg drawtext).

---

## 7. Risiko & Mitigasi
| Risiko | Mitigasi |
|---|---|
| Model M5 sulit di-download / lisensi | Siapkan 3 sumber + fallback proxy mesh |
| Kualitas model rendah (low-poly) | Pilih >100k vertex; smooth shading + bevel modifier |
| Render lama / GPU tidak ada | Draft Eevee resolusi 540×960 dulu, preview sebelum final |
| Refleksi tidak mirip referensi | Panel emissive besar + floor roughness rendah, iterasi preview |

---

## 8. Langkah Eksekusi (setelah plan disetujui)
1. Download & validasi model BMW M5 F90 → `assets/models/`.
2. Script Blender: import model, normalisasi skala & orientasi, setup material.
3. Build studio scene: floor, backdrop, light panels, lighting.
4. Animate camera sesuai shot list; render preview 8–12 frame untuk cek komposisi.
5. Iterasi lighting/material berdasarkan preview.
6. Render full sequence → ffmpeg → MP4 + audio + text.
7. Simpan `.blend`, lapor hasil, minta feedback.

---

**Status: MENUNGGU PERSETUJUAN PLAN.**
