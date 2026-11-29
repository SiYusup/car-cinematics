# VIDEO_PROMPT.md — Prompt Video BMW M5 F90 (AI-First Workflow)

File ini berisi prompt video per-frame dengan format yang sudah Anda tentukan:
`Frame / Action / Camera / Lighting / Model`.

Tujuan: **generate videonya dulu dengan AI**, lalu hasilnya dipakai sebagai referensi motion + gaya sebelum modelling / build scene di Blender.

---

## Cara Pakai

1. Siapkan **1 gambar reference BMW M5 F90** (dari `PROMPT.md` Prompt 1 / turnaround sheet).
2. Upload gambar itu ke Gemini sebagai image reference, lalu sebut sebagai `@BMW M5 2018 - 2026` di setiap prompt.
3. Generate **per frame / per shot** (Google Banana biasanya menghasilkan klip pendek 5–8 detik). Untuk shot yang lebih panjang, generate lebih pendek lalu digabung di editing.
4. Set aspect ratio **9:16** di UI.
5. Gunakan reference image yang **sama** di semua frame agar bentuk mobil konsisten.
6. Kalau ada opsi negative prompt: `text, watermark, extra cars, people, distorted wheels, deformed body`.

---

## Global Settings (berlaku untuk semua frame)

- **Aspect:** 9:16 vertical, 1080×1920
- **Total durasi:** ±13 detik, 24 fps
- **Style:** cinematic automotive commercial, high contrast, glossy reflections, dark studio, cool-grey shadows
- **Subject:** single metallic red BMW M5 F90 sports sedan, always centered
- **Continuity:** identical car design, color, wheels and lighting direction across all frames
- **Output:** no text, no watermark, no people, no extra vehicles (kecuali Frame 6 ada title text)

---

## FRAME PROMPTS

Frame 1: Opening Grille Detail
Action: Static extreme close-up of the front kidney grille and slim LED headlight of the car, with a very slow push-in over 1.5 seconds. Bright white light panels reflect across the glossy red hood surface. Subtle ambient camera shake like a steady cinematic rig. No text, no people.
Camera: Extreme close-up, low front angle, slow dolly-in, shallow depth of field, grille filling most of the frame.
Lighting: Hard reflected softbox streaks on the hood, deep black shadows around the bumper, faint red bounce light near the lower grille.
Model :@BMW M5 2018 - 2026

Frame 2: Headlight to Fender Pan
Action: Smooth slow lateral pan from the left headlight along the hood crease and front fender, following the body line for about 2 seconds. The reflection of a long white light strip travels across the paint as the camera moves. No sudden motion, no text.
Camera: Macro tracking shot, very close to the body surface, low angle, smooth stable horizontal pan, shallow depth of field.
Lighting: Bright moving specular highlight on metallic red paint, dark studio background, cool rim light along the fender edge.
Model :@BMW M5 2018 - 2026

Frame 3: Light Streak Transition
Action: Abstract transition shot: a bright white light streak sweeps horizontally across a completely black frame, briefly revealing a distorted reflection of the car body, then fades to black. Fast, clean, energetic cut for 1 second. No legible text, no people.
Camera: Static abstract close-up of light on dark glossy surface, motion blur on the sweeping streak.
Lighting: Overexposed white light bar moving through darkness, subtle red spill at the edge, high contrast black background.
Model :@BMW M5 2018 - 2026

Frame 4: Hero Center Reveal
Action: The full car is revealed centered in frame as the camera slowly pulls back and orbits slightly to a front three-quarter angle. The car sits on a reflective light-grey floor inside a dark studio, large glowing white light panels above and behind it. Slow majestic motion over 3.5 seconds. No text, no people.
Camera: Wide static-to-orbit pull-back, low three-quarter front angle, car positioned in the lower-center with negative space above, smooth cinematic glide, medium depth of field.
Lighting: Strong rim light from behind outlining the roof and shoulders, wide softbox reflection along the side, bright floor reflection, deep black background, faint red accent near the front splitter.
Model :@BMW M5 2018 - 2026

Frame 5: Low Tracking Profile
Action: Low-angle tracking shot moving alongside the front three-quarter of the car as if gliding over the floor, showing the wheel arch, side skirt and glossy side body for about 2 seconds. The camera stays steady and level while the background light panels drift past. No text, no people.
Camera: Low dolly tracking shot, front three-quarter to side profile, camera height near bumper level, smooth linear motion, shallow depth of field with blurred background panels.
Lighting: Long horizontal softbox reflection along the doors, bright rim on the wheel arch, dark floor with soft mirror reflection, cool shadows.
Model :@BMW M5 2018 - 2026

Frame 6: Final Title Hero Frame
Action: Static low-angle wide shot with the car positioned in the lower half, leaving clean negative space at the top for title text.
Camera: Low-angle wide static shot with top negative space.
Lighting: Atmospheric soft rim lighting outlining the silhouette.
Model :@BMW M5 2018 - 2026

---

## Catatan Tambahan

- **Frame 6** sengaja disisipkan ruang kosong di atas untuk title card "BMW M5 / F90 · CINEMATIC" — teks bisa ditambahkan di editing (Blender / ffmpeg), jadi tidak perlu diminta ke AI.
- Jika AI menghasilkan mobil yang bentuknya berubah-ubah, **perkuat image reference**: upload turnaround sheet dari `PROMPT.md` Prompt 1, lalu ulangi generate dengan prompt yang sama.
- Simpan hasil video per frame ke `reference/video_clips/` dengan nama `clip_01.mp4` … `clip_06.mp4`.
- Setelah semua clip sudah bagus, gabungkan jadi satu video ±13 detik — itu akan jadi **motion reference** untuk animasi kamera di Blender.
- Kalau mau warna mobil selain merah, ganti `metallic red` menjadi `marina bay blue metallic` / `black metallic` di semua frame, lalu regenerate.
