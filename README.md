# AuraTable – Chef's Journey

CT029-3-2 Imaging and Special Effects, Phase 2 (Production).

AuraTable is an interactive dining experience built with **Python Arcade**. It has 4 scenes plus title and ending screens, following the Phase 1 storyboard.
All images are drawn in code with **Pillow**, all sounds are synthesised with **NumPy**, and Scene 3 can be controlled by moving your hand in front of a webcam (**OpenCV**).

## Screenshots

![Gameplay](screenshots/gameplay.png)

## Running

```bash
python -m venv .venv
.venv\Scripts\activate            # Windows
pip install -r requirements.txt
python main.py
```

The first start generates every image and sound into `assets/`, which takes about 6 seconds. After that the files are loaded from disk.

| Option | What it does |
|---|---|
| `python main.py --scene kitchen` | Jump to a scene (`title`, `market`, `kitchen`, `service`, `feast`, `ending`) |
| `python main.py --rebuild` | Regenerate all assets |
| `python -m auratable.assets.build` | Only build the assets |

## Controls

| Scene | Controls |
|---|---|
| Title | ENTER start, C controls, ESC quit |
| 1 Night Market | ENTER starts the 60 s timer, WASD / arrows move |
| 2 The Kitchen | Swipe the mouse **down fast** across a vegetable to chop. Hold SPACE to heat, release to cool, click to stir. R redoes a burnt dish (once) |
| 3 Service Rush | WASD move, E (or click) to pick up at the pass and serve at a table, M mouse-follow, T webcam motion tracking |
| 4 Feast | Click a utensil, then a dish. Drag your glass onto Mr. Vale's glass |
| Anywhere | F11 fullscreen, Ctrl+M mute, ESC menu |

## Scene flow (Phase 1, section 3.5)

```
Title ─iris→ 1 Night Market ─iris/steam→ 2 Kitchen ─steam/spotlight→ 3 Service Rush
      ─spotlight/bloom→ 4 Feast ─fade→ Ending (rating, credits, replay)
```

Each transition has an *out* half that covers the old scene and an *in* half that reveals the new one ([engine/transitions.py](auratable/engine/transitions.py)). That lets both the storyboard panels ("Scene 1 ends with an iris wipe") and the flow chart ("steam dissolve into the kitchen") appear exactly as written.
If the timer runs out in Scenes 1–3, the scene restarts (at most 2 retries), then the story continues.

Final rating = 25% hunt + 30% dish + 30% service + 15% feast, shown as 1–5 stars. The golden **Aura Bloom** ending needs a perfect run: 5 stars **and** an Aura dish from Scene 2. Any other run gets the warm ending with a dimmer glow.

## Project structure

```
main.py                     entry point
auratable/
  config.py                 window size, palette, paths
  window.py                 shared services: resources, audio, state, tracker, transitions
  tracking.py               OpenCV webcam motion tracking (frame differencing)
  engine/
    scene.py                BaseScene: update/draw loop, cameras, input routing
    effects.py              particle engine + presets, screen shake, pop-up text, flyers, easing
    transitions.py          fade, iris, steam, spotlight, bloom
    animation.py            AnimatedSprite (frames switched by elapsed time)
    audio.py                music cross-fade/ducking, loops with live volume and pitch
    ui.py                   text cache, panels, bars, speech bubbles, light masks
    state.py                GameState and star rating
    resources.py            texture / sound cache
  assets/
    art_common.py           Painter (3x supersampled Pillow drawing), gradients, noise
    art_characters.py       Mira, Nana Aura, Mr. Vale, guests, waiter, emotes
    art_props.py            ingredients, stalls, cart, vegetables, pan food, dishes, memory cards
    art_world.py            backgrounds, 3-layer market parallax, tileable textures
    art_fx.py               particle textures, iris/spotlight masks, UI pieces
    sound_gen.py            music, ambience, SFX, formant-synthesised voices
    build.py                writes everything to /assets
  scenes/                   title, market, kitchen, service, feast, ending
```

## Where each effect lives

| Storyboard effect | Code |
|---|---|
| Rain emitter, puddle ripples | `rain_drop`, `ripple` in effects.py, used in market.py |
| Additive lantern / aura glow | `ui.additive()` blend (SRC_ALPHA, ONE) |
| 4-direction walk animation | `AnimatedSprite` + Mira sprite sheet |
| Sparkle burst, item flies to HUD | `sparkle_burst`, `Flyer` (eased arc) |
| Screen shake, circling stars, speed lines | `ScreenShake` (trauma²), `speed_line` |
| Parallax skyline | 3 layers scrolled at 0.15× / 0.45× / 1× camera speed |
| Knife smoothing + motion trail | exponential follow `approach()`, ghost knives |
| Juice splatter, THUD!, combo | `juice_splatter` (gravity + velocity-aligned drops), `PopupText` |
| Flames, steam, smoke scale with heat | three `Emitter`s whose rate changes every frame |
| Food transformation raw→cooked→aura/burnt | cross-faded textures driven by time in each heat zone |
| Sizzle pitch/volume follow heat | `AudioManager.set_loop(volume, speed)` |
| Webcam tracking | tracking.py: absdiff → threshold → dilate → image moments → smoothed centroid |
| Dim light + spotlight on the critic | soft hole mask + additive glows |
| Bite, crumbs, dish empties | `Bite` animation, `crumbs`, plate fill levels |
| Food-to-memory transformation | dish fades into rising sparkles, card scales up with bloom |
| Glass clink light burst, confetti | `light_burst`, `confetti` |

## Notes

- All assets are generated by this project. No third-party images or sounds are used.
- The voices are "babble" speech made by formant synthesis (vowel resonances applied to a buzzing tone). Speech bubbles show the subtitles.
- If no webcam is found, Scene 3 falls back to mouse control automatically.
- When zipping the source for submission, leave out `.venv/` (and optionally `assets/`, which is regenerated on first run).
