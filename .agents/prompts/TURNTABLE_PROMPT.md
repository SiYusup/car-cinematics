# TURNTABLE_PROMPT.md — Mobil Berputar Lambat di Studio Venue

File terpisah khusus prompt **mobil berputar lambat (360° turntable)** di dalam venue studio.
Format sama seperti `VIDEO_PROMPT.md`: `Frame / Action / Camera / Lighting / Model`.

Tujuan: AI "membangun" mobilnya dari segala sisi — **kamera diam, mobil berputar**, pencahayaan tetap dari segala arah supaya bentuk, proporsi, dan detailnya terbaca jelas. Hasilnya dipakai sebagai referensi modelling sebelum build di Blender.

---

## Cara Pakai

1. Siapkan 1 gambar reference BMW M5 F90 (dari `PROMPT.md` Prompt 1 / turnaround sheet).
2. Upload sebagai image reference di Gemini, sebut `@BMW M5 2018 - 2026` di setiap prompt.
3. Set aspect ratio **9:16** di UI.
4. Generate per frame — tiap klip ~6 detik untuk rotasi penuh 360°.
5. Negative prompt (jika tersedia): `text, watermark, extra cars, people, distorted wheels, deformed body, camera movement`.

---

## Global Settings

- **Aspect:** 9:16 vertical, 1080×1920
- **Durasi tiap turntable:** ~6 detik untuk 1 putaran penuh 360°
- **Subject:** single metallic red BMW M5 F90, selalu di tengah frame
- **Kamera:** **100% statis** — tidak boleh orbit, zoom, atau goyang
- **Venue:** dark cinematic studio, reflective light-grey floor, glowing white light panels, faint red accent
- **Output:** no text, no watermark, no people, no extra cars

---

## FRAME PROMPTS

Frame 1: Slow 360 Turntable in Studio Venue
Action: A single car rotates very slowly and continuously on an invisible turntable at the center of a dark cinematic studio venue, completing one full 360-degree rotation over 6 seconds. The camera stays completely static while the car turns, revealing the front, both sides, the rear, and every angle evenly. The reflective floor and glowing light panels remain fixed, so their reflections slide smoothly across the rotating glossy body. Calm, premium, no sudden motion. No text, no people, no extra cars.
Camera: Completely static wide three-quarter shot, fixed tripod at slightly low height, entire car always fully visible and centered, no orbit, no zoom, no shake, medium depth of field.
Lighting: Fixed symmetrical studio rig — large white softbox panels above and behind the car, slim vertical strip lights on the left and right, a continuous soft rim light outlining the silhouette through the entire rotation, bright soft reflection on the floor, deep black background, faint red accent glow low near the floor.
Model :@BMW M5 2018 - 2026

Frame 2: Low-Angle Turntable Detail
Action: The same car rotates slowly on a turntable at center frame, but seen from a much lower angle close to bumper height, completing one full 360-degree turn over 6 seconds. The camera is locked in place while the car turns, so the wheels, side skirts, front splitter and rear diffuser pass by in sequence. Dramatic and imposing, smooth constant speed. No text, no people.
Camera: Static locked low-angle wide shot at bumper height, car centered, full body visible, no camera movement at all, shallow depth of field with softly blurred background light panels.
Lighting: Strong overhead softbox reflection running along the roofline and hood, hard rim light behind separating the car from the black background, bright floor reflection under the wheels, subtle red bounce near the front and rear bumper.
Model :@BMW M5 2018 - 2026

Frame 3: Studio Venue Establishing Shot
Action: Slow forward dolly into a dark cinematic car studio venue, revealing a single car parked centered on a polished light-grey reflective floor, surrounded by large glowing white light panels and slim vertical strip lights. The camera glides forward for 3 seconds and settles into a wide hero framing with clean negative space above. No text, no people.
Camera: Slow smooth forward dolly, wide shot from mid height, ending perfectly centered with the car in the lower half of the frame, no orbit.
Lighting: Bright pool of light on the floor around the car, symmetrical white panels above and behind, walls fading into darkness, cool grey shadows, faint red accent glow low near the floor, high contrast.
Model :@BMW M5 2018 - 2026

---

## Catatan Tambahan

- **Frame 1–2 (turntable)** dipakai sebagai referensi modelling: cek proporsi dan samakan bentuk mobil dari semua sisi sebelum build di Blender.
- Simpan hasilnya ke `reference/video_clips/` dengan nama `turntable_01.mp4`, `turntable_02_low.mp4`, `venue_establisher.mp4`.
- Kalau bentuk mobil berubah-ubah selama rotasi, perkuat reference: upload turnaround sheet dari `PROMPT.md` Prompt 1 lalu generate ulang.
- Kalau mau warna lain, ganti `metallic red` dengan `marina bay blue metallic` / `black metallic` di semua frame.
