# PROMPT.md — Reference Image Pack untuk BMW M5 Cinematics

Kumpulan prompt siap pakai untuk **Google Banana / Gemini Image Generation** (aka "nano banana").
Tujuan: menghasilkan gambar referensi untuk modelling, environment design, lighting, dan composition sebelum dibangun di Blender.

---

## Cara Pakai di Google Banana (Gemini)

1. Paste prompt ke Gemini (mode **Generate Images**), lalu set aspect ratio di UI:
   - Turnaround / sheet → **16:9** atau **3:2**
   - Shot composition → **9:16**
2. Gemini lebih responsif terhadap **kalimat deskriptif natural** daripada keyword singkat dipisah koma. Prompt di bawah sudah ditulis dalam bentuk kalimat.
3. Untuk konsistensi antar gambar: generate **Prompt 1 dulu**, lalu upload hasilnya sebagai **reference image** untuk prompt berikutnya (Prompt 2–5).
4. Teks label pada gambar hasil Gemini kadang tidak presisi — tidak apa-apa, ini hanya referensi visual. Label bisa ditambahkan nanti di Blender / editor.
5. Hindari meminta "foto orang" atau logo resmi BMW yang terlalu detail; fokus pada bentuk, proporsi, dan material.

---

## BAGIAN A — TURNAROUND & MODEL SHEET (BMW M5 F90)

### Prompt 1 — Turnaround Sheet Utama (PALING PENTING)
```
Create a professional automotive design turnaround reference sheet of a 2018-2023 BMW M5 F90 sports sedan. Show the exact same car in six consistent views arranged in a clean grid: front view, front three-quarter view, side profile view, rear three-quarter view, rear view, and top-down view. Use orthographic camera projection with no perspective distortion so proportions are accurate for 3D modelling. The car is a low, wide four-door sedan with an aggressive front bumper, large kidney grille, slim angular LED headlights, flared wheel arches, quad exhaust tips at the rear, and a subtle rear spoiler. Body color is a deep metallic red with a glossy clearcoat finish. Place every view on a neutral light-grey seamless background with soft even studio lighting and a simple ground shadow. Keep all views identical in scale, wheel size, ride height, and detailing. No text, no watermark, no extra objects. High detail, clean lines, technical design sheet aesthetic.
```

### Prompt 2 — Front Fascia Detail Sheet
```
Create a close-up design reference sheet of the front fascia of a 2018-2023 BMW M5 F90. Show three aligned panels: a straight-on front view of the large kidney grille and slim LED headlights, a close detail of the left headlight showing the internal projector and daytime running light signature, and a close detail of the aggressive lower front bumper with large air intakes and splitter. Metallic red glossy body paint, black gloss grille, sharp precise panel gaps. Neutral light-grey studio background, soft even lighting, orthographic framing, technical automotive design sheet style. Match the proportions of a wide low performance sedan. No text, no watermark.
```

### Prompt 3 — Rear & Side Detail Sheet
```
Create a design reference sheet of the rear and side details of a 2018-2023 BMW M5 F90 sports sedan. Show three aligned panels: a straight rear view with slim LED taillights, a quad exhaust diffuser and a small lip spoiler, a close detail of the taillight internally, and a side profile showing the wheel arch flare, door handle, side skirt and the long low sedan proportion. Metallic red glossy paint, dark tinted windows, multi-spoke alloy wheels. Neutral light-grey background, soft studio lighting, orthographic technical sheet style, consistent scale across panels. No text, no watermark.
```

### Prompt 4 — Wheels, Brakes & Trim Sheet
```
Create a technical design reference sheet showing the wheels and trim details of a 2018-2023 BMW M5 F90. Show a large five double-spoke alloy wheel in three-quarter view with a performance brake disc and blue M brake caliper behind it, a close view of the tyre sidewall and wheel centre cap, and a small panel of exterior trim details including the M badge, mirror cap, and door handle. Clean neutral grey background, soft even studio lighting, sharp technical illustration style, high material detail on brushed metal, rubber and gloss paint. No text, no watermark.
```

### Prompt 5 — Interior / Cockpit Sheet
```
Create a design reference sheet of the interior of a 2018-2023 BMW M5 F90. Show the driver cockpit from a wide dashboard view with a digital instrument cluster, a sporty leather steering wheel with M stitching, centre console with gear selector and driving mode controls, and a front sport seat with bolsters and perforated leather. Black leather with red stitching, carbon fibre trim accents, ambient light strips. Neutral grey background, soft even lighting, clean technical automotive interior sheet style, three aligned panels. No text, no watermark.
```

---

## BAGIAN B — DESIGN TEMPAT / STUDIO SET

### Prompt 6 — Studio Set Design (Environment Utama)
```
Design a cinematic car photography studio set for a vertical automotive video. A seamless endless cyclorama with a deep matte black background wall and a light cool-grey reflective floor that fades softly into darkness. Above and behind the car, position several large rectangular white diffused light panels that appear as bright glowing strips, creating strong reflections on a glossy car body. Add two slim vertical light bars at the left and right edges, and a subtle faint red accent glow low near the floor. The floor is clean polished concrete with a soft mirror-like reflection, no visible seams or props. Wide establishing view of the empty studio set, minimal and premium, high contrast between the bright floor pool of light and the dark surroundings. Cinematic, photorealistic, 3D render aesthetic like a Blender Cycles render. No car, no people, no text.
```

### Prompt 7 — Studio Lighting Rig Diagram
```
Create a clean top-down lighting plan diagram for a cinematic car studio shoot. Show a central rectangular car footprint in the middle, surrounded by large softbox panels above, two slim strip lights on the left and right sides, a bright rectangular backlight behind, and a low red accent light in front. Use simple geometric shapes with arrows pointing toward the car, on a dark background with thin white lines and subtle labels for each light type. Minimal technical diagram style, flat vector-like illustration, easy to read, symmetrical layout, no photorealism, no text clutter.
```

### Prompt 8 — Floor & Backdrop Material Reference
```
Create a material reference sheet with three square swatches for a cinematic car studio. Swatch one: polished light grey concrete floor with subtle roughness variation and soft reflections. Swatch two: deep matte black seamless backdrop absorbing light. Swatch three: a bright white diffused light panel surface with a soft glow. Show each material under neutral lighting with a small angled surface to reveal reflection behaviour. Clean material library presentation, photorealistic, neutral grey surrounding background. No text, no watermark.
```

---

## BAGIAN C — LIGHTING, MATERIAL & MOOD

### Prompt 9 — Lighting Mood Reference
```
Create a cinematic lighting mood reference for a red sports sedan in a dark studio. The car body is lit by a large bright overhead panel creating a long white highlight running along the hood and roof, a hard rim light from behind separating the car from the black background, and a soft red bounce light near the front bumper. Deep shadows with cool blue-grey tones, bright crisp highlights, high contrast, subtle volumetric haze in the air. Photorealistic automotive advertising lighting, 16:9 cinematic frame, no text, no people.
```

### Prompt 10 — Car Paint Finish Options
```
Create a material swatch sheet showing five glossy automotive paint finishes for a performance sedan, presented as curved metal panels that reveal reflections: deep metallic red, midnight black metallic, marina bay blue metallic, silver grey metallic, and satin matte white. Each panel shows a strong softbox reflection and clearcoat depth. Neutral grey background, soft even lighting, premium automotive material presentation, photorealistic, five even swatches in a row. No text, no watermark.
```

### Prompt 11 — Reflection & Caustic Reference
```
Create a close-up abstract reference image of glossy car paint reflections. Show smooth flowing white light streaks and soft rectangular softbox reflections bending across a curved deep-red metallic surface, with subtle red and cool blue color shifts, a few tiny water droplets and dust particles for realism. Extremely sharp reflections, high contrast, premium automotive photography detail, dark surroundings. No car shape, no text, no watermark.
```

---

## BAGIAN D — SHOT COMPOSITION & GRAFIS

### Prompt 12 — Hero Composition (9:16 Vertikal)
```
Create a vertical 9:16 cinematic hero shot composition reference of a metallic red BMW M5 F90 sports sedan centered in frame inside a dark studio with a bright reflective floor. Low three-quarter front angle, car positioned in the lower-middle of the frame, large white light panels glowing above and behind, dramatic rim lighting, strong floor reflection, dark negative space at the top of the frame reserved for a title. High contrast, glossy highlights, shallow depth of field with softly blurred background panels, photorealistic Blender Cycles render aesthetic. No text, no watermark, no people.
```

### Prompt 13 — Storyboard Sheet (6 Shot)
```
Create a six-panel cinematic storyboard sheet for a 13-second vertical car commercial, arranged as two rows of three frames. Panel 1: extreme close-up of a car grille with bright reflections. Panel 2: macro pan across a headlight. Panel 3: abstract white light streak transition. Panel 4: wide hero shot of a red sports sedan centered in a dark studio with reflective floor. Panel 5: low front three-quarter tracking shot of the same car. Panel 6: final wide hero shot with empty space for a title. Consistent car design and lighting across all panels, vertical 9:16 frames within the sheet, clean black gutters between panels, cinematic high-contrast style, no text, no watermark.
```

### Prompt 14 — Title Card / Typography
```
Design a minimal cinematic title card for an automotive video. Deep black background with a very subtle dark grey gradient and faint red glow at the bottom edge. Centered modern bold sans-serif typography reading "M5" in large letters, with a smaller line underneath reading "F90 · CINEMATIC". Clean, premium, minimal, high contrast, thin letter spacing, no other objects, no watermark. Vertical 9:16 composition.
```

---

## Catatan Tambahan
- Untuk hasil terbaik, generate Prompt 1 **tanpa reference image**, lalu pakai hasilnya sebagai reference untuk Prompt 2–5 dan Prompt 12–13.
- Jika ingin warna lain (misal Marina Bay Blue), ganti frase `deep metallic red` di semua prompt dengan warna yang diinginkan, lalu regenerate.
- Hasil gambar dipakai sebagai **referensi visual di Blender**, bukan di-import langsung ke render.
- Simpan hasil generate ke folder `reference/` dengan nama `ref_turnaround.png`, `ref_studio.png`, dll., agar mudah ditautkan saat modelling.
