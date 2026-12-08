# Milo Animation Formula — Scene-Locked

**Story:** *Milo the Orange Cat and the Rain Lantern* — a 60-second AI animation short.
**Rule zero:** the LOCK blocks below are pasted **verbatim** into every prompt. Nothing
in them ever changes between scenes. Only the [SCENE] and [CAMERA] slots change.

## 1. Character lock — Milo

Milo is a small orange tabby cat, 3/4 view, eye level, standing 38 cm tall at the
shoulder in frame (roughly 1/3 of frame height in a medium shot).

| Trait | Locked value |
|---|---|
| Coat | Orange tabby, base `#E8963C`, dark-ginger stripes `#B45A1B` |
| Markings | Exactly 3 dark-ginger stripes on the forehead, forming an "M"; 5 stripes per flank; white chest patch; cream belly `#F5E3C2` |
| Eyes | Amber `#D98E1F`, round, 11 mm apart in close-up, catchlight at 10 o'clock |
| Nose / mouth | Brick-pink nose `#C96A5A`; small closed-mouth smile |
| Scarf | Faded red scarf `#A63A2E`, frayed at the left end, knot on the right side of the neck, tail hangs 12 cm |
| Tail | Long, 6 dark rings, tip cream, held low in rain, raised when the lantern lights |
| Proportions | Head 1/3 of body length; ears 4 cm tall, pointed, pink inner ear `#E8A0A0` |
| Gait | Slow trot, 2 steps per second, paws lift 3 cm, tail sways 8° |

**Drift check:** every generated frame must show 3 forehead stripes, the red scarf
knot on the right, and amber eyes. Any frame missing one is rejected and regenerated
with the same seed.

## 2. Look lock — grade and camera

- **Resolution / frame rate:** 1280x720 master, 24 fps, 16:9. Upscale to 3840x2160
  for delivery.
- **Lens:** 35 mm equivalent, f/2.8, shallow depth of field; Milo sharp, background
  bokeh at 40% blur.
- **Colour pipeline:** ACEScg, contrast 1.15, saturation 1.05, teal shadows `#1B2A33`,
  lantern amber `#FFB347`, skin/fur warmth +8. Film grain 8%, vignette 12%.
- **Rain:** medium rain, 60 drops per frame visible, streak length 18 px, splash rings
  on cobbles every 0.4 s. Rain never stops until scene 5, then eases to drizzle.
- **Lighting:** cool moonlight key 4200 K from upper left at 35°; warm lantern
  practical 2700 K once lit, intensity ramps 0 → 100% across scenes 3–5.
- **Camera grammar:** static wide for scene 1; slow push-in 5% per second for scenes
  3–4; low angle (15° below eye level) for scene 2; close-up (head + shoulders) for
  scene 5; crane up 2 m for scene 6. No handheld shake, no whip pans, no jump cuts
  except on the lantern chime.

## 3. Sound lock

One continuous bed, mixed once, reused in every scene — never re-generated per scene.

| Layer | Setting |
|---|---|
| Rain bed | Stereo rain loop, -18 dB, low-pass 4 kHz, same 60 s loop in all scenes |
| Lantern hum | 220 Hz sine + soft 440 Hz overtone at -12 dB relative, -24 dB overall; silent in scenes 1–2, fades in from scene 3, full in scene 5 |
| Footsteps | Soft wet-paw pads, -30 dB, 2 steps per second, panned with Milo's screen position |
| Music | A-minor piano, 72 bpm, sparse: one chord per 4 bars, -20 dB; swells +3 dB in scene 5 |
| Chime | Single lantern chime, 880 Hz, -14 dB, exactly on every cut |
| Voice | No dialogue. Milo's purr in scene 6 only, 25 Hz, -28 dB |

**Mix rule:** rain is always the loudest layer; hum never masks the piano; the chime
is the only sound allowed to sit above -16 dB.

## 4. Prompt template (copy-paste)

```
[LOCK] Milo, small orange tabby, 3 dark-ginger forehead stripes, amber eyes,
cream belly, faded red scarf, 3/4 view, eye level. Seed 7701. 1280x720, 24fps,
35mm, f/2.8, teal shadows #1B2A33, lantern amber #FFB347, wet cobbles, rain,
grain 8%.
[SCENE] <one sentence: place, action, story beat>
[CAMERA] <shot size, angle, movement, duration in seconds>
[SOUND] rain -18dB, lantern hum 220Hz -24dB, soft steps, A-minor piano 72bpm,
chime per cut.
[GRADE] ACES, contrast 1.15, saturation 1.05.
Negative: no second cat, no text, no watermark, no extra stripes, no blue scarf,
no daylight, no people.
```

## 5. Workflow and tool chain

1. **Reference sheet (once):** generate Milo's character sheet in Midjourney v7
   (`--ar 3:2 --style raw --seed 7701`), 4 views (front, 3/4, side, close-up).
   Pick the best 3/4 view; that image is the seed image for every scene.
2. **Video:** Runway Gen-4, image-to-video, 10 s per scene, CFG 7.5, seed 7701,
   motion brush only on Milo and the rain. One scene at a time, in story order.
3. **Upscale:** Kling 2.1, 4K upscale, denoise 0.25, detail 0.6.
4. **Edit:** DaVinci Resolve 19, timeline 24 fps, LUT `MiloRain.cube` (teal shadows,
   amber highlights), cuts only on the chime, cross-dissolve 8 frames max.
5. **Sound:** Reaper 7, one session, the bed above; automate the hum fade scenes
   3–5; loudness-normalise to -14 LUFS.
6. **QC gate (every scene):** stripes = 3, scarf knot right, eyes amber, seed 7701
   in metadata, rain present until scene 5, hum level matches the scene table.
   Fail any check → regenerate that scene only, same seed, same seed image.
7. **Export:** H.264, 3840x2160, 24 fps, 20 Mbps, AAC 320 kbps.

## 6. Scene-by-scene application

| # | Scene (10 s each) | Prompt slot | Camera | Sound |
|---|---|---|---|---|
| 1 | Rainy street at night. Milo enters from the left, shakes rain off his ears, trots down wet cobbles past shuttered shops. | Rainy street, Milo enters left, shakes rain off | Wide, static, eye level | Rain -18 dB only; no hum yet |
| 2 | Alley puddle. Milo stops, sees his own reflection ripple; a drop falls from his whisker. | Alley puddle, Milo watches his reflection | Low angle 15°, slow push-in | Rain + soft steps |
| 3 | Shop window. Behind the glass a paper lantern glows faintly; Milo presses his nose to the glass. | Shop window, paper lantern glowing inside | Close-up, static | Rain + hum fades in -30 dB |
| 4 | Milo reaches the lantern. He paws the shop door open, slips inside, the lantern sways above him. | Milo opens the door, lantern sways overhead | Push-in 5%/s, eye level | Hum -24 dB, piano enters |
| 5 | Lantern lit. Milo touches the lantern with one paw; it flares warm amber, a halo fills the room, rain outside slows to drizzle. | Lantern flares amber, warm halo, Milo lit gold | Close-up head+shoulders, slow orbit 20° | Hum full, piano +3 dB, chime |
| 6 | Dawn. The lantern's glow fades to embers; Milo curls asleep beneath it, tail wrapped around his paws, first grey light in the window. | Dawn, lantern embers, Milo curls asleep | Crane up 2 m, wide | Rain fades out, purr 25 Hz, piano resolves |
| 7 | End card (3 s). Lantern glow holds on black; title "Milo and the Rain Lantern" fades in, amber on dark teal. | Black, lantern glow, title card | Static | Chime once, then silence |

**Continuity notes:** Milo enters every scene from the side he exited in the last
one; the scarf's frayed end always points left; the lantern's glow is the only warm
light source after scene 3; rain intensity is the story's clock — heavy (1–2),
steady (3–4), drizzle (5), gone (6).

## 7. Why it holds

One verbatim LOCK block + one fixed seed + one sound bed + one grade = four locks
that never move. Only [SCENE] and [CAMERA] change, so drift has nowhere to hide,
and the QC gate catches what slips through. A stranger can run this formula with
no questions: every number is in the tables above.
