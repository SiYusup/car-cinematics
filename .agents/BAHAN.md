# BAHAN.md — Checklist Persiapan Bahan & Skill

Checklist ini dipakai sebelum masuk **Gate 2** (`PLANNING.md` §6 / `TECH_SPEC.md` §4.3).
Centang item setelah benar-benar siap. **Tech spec sudah dibuat** di `.agents/tech-specs/2026/TECH_SPEC.md`.

---

## 1. Software & Tools

| ✓ | Item | Status | Keterangan |
|---|---|---|---|
| [x] | Blender 5.2 | Terinstall | `C:\Program Files\Blender Foundation\Blender 5.2\blender.exe` |
| [x] | Blender 3.6 (fallback) | Terinstall | `C:\Program Files\Blender Foundation\Blender 3.6\blender.exe` |
| [x] | Python 3.14 | Terinstall | `C:\Python314\python.exe` |
| [x] | PIL 12.2.0 | Terinstall | Utility contact sheet |
| [x] | FFmpeg | Terinstall | Assembly MP4, crop, drawtext |
| [x] | yt-dlp | Terinstall | Download referensi/model |
| [x] | Node 24 + npm 11 | Terinstall | Untuk `npx skills` |
| [ ] | Git (opsional) | Cek | Untuk version control `.blend` & dokumen |

---

## 2. Skill dari `@find-skills`

Verifikasi: install count dari skills.sh, GitHub stars per 29 Nov 2026.
Detail lengkap ada di `PLANNING.md` §5.

### 2.1 Paket Utama — Blender (REKOMENDASI)
Repo `RobLe3/cc-blender-skill` (⭐198, MIT, update Okt 2026). Install sekaligus:

```bash
npx skills add roble3/cc-blender-skill -g -y
```

| ✓ | Skill | Installs | Fungsi |
|---|---|---|---|
| [ ] | `blender-modeling` | 5.1K | Body, grille, velg (M.1–M.4) |
| [ ] | `blender-materials` | 3.9K | Cat metalik, kaca, rubber, chrome |
| [ ] | `blender-lighting` | 2.8K | Rig studio (M.7) |
| [ ] | `blender-cameras` | 2.5K | Keyframe kamera S1–S6 |
| [ ] | `blender-animation` | 3.1K | Gerak kamera & turntable |
| [ ] | `blender-rendering` | 3K | Eevee draft / Cycles final |
| [ ] | `blender-uv-texturing` | 2.4K | UV & texture |
| [ ] | `blender-export` | 3.2K | Export GLB / render |
| [ ] | `blender-pro-workflow` | 2.8K | Struktur scene & naming |
| [ ] | `text-to-blender` | 2.5K | Blocking awal dari prompt |

### 2.2 Tambahan

| ✓ | Skill | Installs / Stars | Install command |
|---|---|---|---|
| [ ] | `affaan-m/ecc@video-editing` | 19.9K / ⭐312K | `npx skills add affaan-m/ecc@video-editing -g -y` |
| [ ] | `affaan-m/ecc@blender-motion-state-inspection` | 9.6K / ⭐312K | `npx skills add affaan-m/ecc@blender-motion-state-inspection -g -y` |
| [ ] | `EL4CTEO/blender-skills@blender-core` | 1.7K / ⭐3.070 | `npx skills add EL4CTEO/blender-skills@blender-core -g -y` |
| [ ] | `EL4CTEO/blender-skills@blender-asset-qa` | 1.4K / ⭐3.070 | `npx skills add EL4CTEO/blender-skills@blender-asset-qa -g -y` |
| [ ] | `vladmdgolam/agent-skills@blender-mcp` | 2.8K | `npx skills add vladmdgolam/agent-skills@blender-mcp -g -y` (opsional) |

### 2.3 Hati-hati / tidak direkomendasikan

| Skill | Alasan |
|---|---|
| `proyecto26/blender-ai-plugin@vehicle-artist` | Hanya 22 installs — belum cukup terverifikasi |
| `cecil-ia-labs/ffmpeg-dev@ffmpeg-video-editing` | 16 installs — lebih aman pakai `affaan-m/ecc@video-editing` / ffmpeg langsung |

---

## 3. Aset Referensi (sudah siap di `reference/`)

| ✓ | Grup | Jumlah | Lokasi |
|---|---|---|---|
| [x] | Video referensi + frame split | 1 mp4 + 67 frame | `reference/ref.mp4`, `ref-ezgif-split/` |
| [x] | Turnaround / model sheets | 9 gambar | `reference/Result Google Banana/Car/` |
| [x] | Venue & lighting plan | 10 gambar | `reference/Result Google Banana/Venue/` |
| [x] | Shot composition | 25 gambar | `reference/Result Google Banana/Shot Composition/` |
| [x] | Video AI (motion ref) | 2 mp4 | `reference/Result Google Banana/Video/` |
| [x] | Contact sheet | 4 jpg | `reference/contact*.jpg` |

---

## 4. Aset 3D yang Perlu Disiapkan

| ✓ | Item | Strategi | Prioritas | Lokasi target |
|---|---|---|---|---|
| [ ] | Model BMW M5 F90 (body) | Build manual via `bpy` **atau** GLB cadangan | TINGGI | `assets/models/m5_f90.blend` / `.glb` |
| [ ] | Grille + headlight + taillight | Build manual | TINGGI | included in model |
| [ ] | Velg + ban + kaliper biru | Build manual | TINGGI | included in model |
| [ ] | Trim (spion, handle, badge, splitter) | Build manual | MEDIUM | included in model |
| [ ] | Interior/kokpit | Sederhana (opsional) | RENDAH | included in model |
| [ ] | Cyclorama + lantai reflektif | Build manual | TINGGI | `scenes/` |
| [ ] | Panel cahaya emissive | Build manual | TINGGI | `scenes/` |

### Sumber model cadangan (jika modelling manual kurang bagus)
| ✓ | Sumber | format | Lisensi | Catatan |
|---|---|---|---|---|
| [ ] | `getglb.com/vehicles/bmw-m` | GLB | cek | ~640k vertex |
| [ ] | Sketchfab "2018 BMW M5 (F90)" uid `7e76fd2d...` | GLB/FBX/OBJ | CC-BY | Butuh login |
| [ ] | Meshy / Tripo free gallery | GLB/OBJ | cek | Gratis dengan akun |

> **Constraint wajib:** dimensi F90 4.945 × 1.903 × 1.473 m, wheelbase 2.972 m, velg 20". Lihat `TECH_SPEC.md` §2.3.

---

## 5. Tekstur & HDRI

| ✓ | Item | Status | Lokasi target |
|---|---|---|---|
| [ ] | HDRI studio (opsional) | perlu dicari/download | `assets/textures/studio_hdri.hdr` |
| [ ] | Floor roughness/normal map | bisa prosedural | `assets/textures/` |
| [ ] | Car paint map | prosedural dari material | `assets/textures/` |
| [ ] | Reflective panel texture | emissive, tanpa tekstur | — |

---

## 6. Audio

| ✓ | Item | Status | Lokasi target |
|---|---|---|---|
| [ ] | Beat cinematic (13 detik) | perlu source bebas royalti / ekstrak dari `ref.mp4` | `assets/audio/beat.mp3` |
| [ ] | Engine rev (opsional) | perlu source | `assets/audio/engine.mp3` |
| [ ] | Pastikan lisensi & atribusi | belum | catat di bawah |

**Atribusi audio:**
```
(siapa / sumber / lisensi — diisi setelah bahan didapat)
```

---

## 7. Font & Grafis

| ✓ | Item | Status | Keterangan |
|---|---|---|---|
| [x] | Arial | Terinstall (Windows) | Fallback title card |
| [ ] | Montserrat | perlu download | Pilihan utama title card |
| [ ] | Logo/badge M5 | dari referensi AI | Untuk detail grille |

---

## 8. Folder Kerja

| ✓ | Folder | Status |
|---|---|---|
| [x] | `.agents/` | Sudah ada |
| [x] | `reference/` | Sudah ada |
| [x] | `scripts/` | Sudah ada |
| [ ] | `assets/models/` | Perlu dibuat |
| [ ] | `assets/textures/` | Perlu dibuat |
| [ ] | `assets/audio/` | Perlu dibuat |
| [ ] | `scenes/` | Perlu dibuat |
| [ ] | `renders/` | Perlu dibuat |
| [ ] | `output/` | Perlu dibuat |

Buat sekaligus:
```powershell
$root = "D:\Pribadi\Project\November\Blender\Car_Cinematics"
"assets\models","assets\textures","assets\audio","scenes","renders","output" | ForEach-Object {
  New-Item -ItemType Directory -Force -Path (Join-Path $root $_) | Out-Null
}
```

---

## 9. Estimasi Kebutuhan

| Item | Estimasi |
|---|---|
| Storage frame render (312 @1080×1920 PNG) | 0.6–1.2 GB |
| Storage project total | 2–3 GB |
| Waktu render final (Cycles, CPU) | 1–4 jam (tergantung hardware) |
| Waktu install skill | ±5–10 menit |

---

## 10. Status Gate 2

Gate 2 selesai jika:
- [ ] Semua skill di §2.1 terinstall
- [ ] Folder di §8 sudah dibuat
- [ ] Model M5 tersedia (§4)
- [ ] Audio & font siap (§6–7)
- [ ] User menyetujui untuk lanjut ke **Gate 3 (blockout + 8 frame preview)**

**Catatan:** Tech spec sudah dibuat. Bahan yang belum siap kebanyakan adalah model 3D, audio, dan skill — semua sudah ada strategi & source cadangannya.
