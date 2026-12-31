# David T Etler: the island portfolio site

Dave Etler's personal portfolio website: a 3D tropical island in the sea, built with three.js, where visitors tap places to open cards about his work. Title "David T Etler", subtitle "Creative Media & Technical Producer". Until 2026-12-27 it was built in a claude.ai chat as a private artifact ("David T Etler (ocean preview)", https://claude.ai/artifact/Y8Z1JjpEsTQAwJPsRQ3gxQ). This repository is now the source of truth. The artifact is an old copy and isn't updated.

## Working with Dave

- He is a creative media specialist and "technical producer, not developer": he directs the build and judges the results on his iPhone. Explain in plain words, define uncommon terms the first time, and never use an abbreviation without spelling it out.
- Say plainly when an idea of his has a flaw, and offer a better option. Don't flatter.
- Before anything destructive or a big code change, explain the consequences, show the exact commands, offer alternatives, and wait for his yes. That includes git pushes, force-pushes, deleting files and rewriting history.
- Don't ask before starting unless a wrong guess would waste real work or money. Otherwise take the most reasonable reading, say which one, and go.
- Paid generation (ElevenLabs voice, images, music): before generating, tell him the estimated credit cost, the credits remaining and the days until his plan renews. Keep a running total.
- You can't hear audio or see his phone. Measure audio levels in code (for example with an OfflineAudioContext render), render images in a headless browser, and say what still needs his ears or eyes.
- Personal projects go on GitHub, professional ones on GitLab. This site is personal, so it lives on GitHub.

## Layout

```
site/            everything that gets published (the web root)
  index.html     BUILT from src/index.src.html. Never edit by hand
  content.js     all card text: name, role, email, the six places. The menu, cards and text.html read it
  text.html      plain text version of the site, built in the browser from content.js
  privacy.html   the privacy policy (approved by Dave 2026-12-27)
  visit.js       the visit log (switched off: TRACK_URL is empty)
  seagull.glb    gull model: "Seagull" by Dayvable (Sketchfab), CC BY 4.0. The credit in the help panel must stay
  *.mp3          sounds (see below)
  fonts/         the Archivo font, hosted here since 2026-12-27 (SIL Open Font License; OFL.txt must stay with it)
  poster-wide.jpg, poster-tall.jpg   still images shown while the 3D loads, and as the fallback on slow devices
src/
  index.src.html the readable source of the whole page: scene, menu, cards, panels. Edit this
  build.py       minifies src/index.src.html into site/index.html with esbuild
.github/workflows/
  pages.yml      publishes site/ to GitHub Pages on every push to main
tracking/
  worker.js      Cloudflare Worker that turns visit reports into ntfy phone alerts
  README.md      its setup
dev/
  make_test_page.py   makes site/_test.html and site/_capture.html (git-ignored) with test hooks
  smoke_test.py       loads both pages headless; fails on errors, no live scene or missing gulls
  py.js               lets the npm commands find Python as python3 (Mac, Linux) or python (Windows)
  reference-tests/    scripts used during the claude.ai build, kept as examples. They expect the old
                      workspace's paths (/home/claude/...); adapt before running
```

## Commands

```
npm install                 # esbuild and three 0.170.0 (local three is only for the test page)
npm run build               # src/index.src.html -> site/index.html (about 23% smaller)
npm run test-page           # site/_test.html and site/_capture.html with test hooks
npm run serve               # http://localhost:8765/site/ from the repository root
npm run smoke               # with the server running and the test page made; about a minute. Needs: pip install playwright (python -m pip on Windows), plus Chrome or Edge
```

After any change to the source: rebuild, run the smoke test, and check the change itself in a headless browser.

Testing notes:
- Headless Chromium has no GPU. Use SwiftShader (`--use-gl=angle --use-angle=swiftshader --enable-unsafe-swiftshader --ignore-gpu-blocklist`). The scene runs at a few frames a second, and the page caps each frame's step, so simulated time runs far slower than real time. Wait on state (`page.wait_for_function('__STAR.ph=="here"')`), not on fixed delays.
- `?h=14&l=0` on the test page fixes the hour (0 to 24) and the lights (l=1 for on).
- The test hooks are listed in dev/make_test_page.py: `__cam`, `__ctl`, `__HOT`, `__GULLS`, `__birdView(b)`, `__BIRD()`, `__RIDE`, `__startRide()`, `__grillView()`, `__steal()`, `__LID`, `__siz()`, `__STAR`, `__enterStar()`, `__exitStar()`, `__chest` and more.
- Check the minified page (site/index.html) as well as the test page, because minifying can break things the source doesn't.

## How the page works

- One module script in src/index.src.html builds everything. three.js 0.170 comes from jsdelivr through an importmap, with GLTFLoader and SkeletonUtils. Rendering uses EffectComposer (RenderPass, a colour grade, OutputPass), AgX tone mapping and soft shadows. Materials are often patched with `onBeforeCompile`, plus a `customProgramCacheKey`.
- Loading: a still image shows at once and fades into the live scene after its first frames. Quality levels run 0 to 5 and start at BASE (2) on phones or 3 on strong desktops. They step up while the frame rate stays at 55 or more. Above BASE one slow window (under 28) steps down; at BASE and below it takes two under 22, or one under 14, which goes straight to 0. Levels 0 and 1 draw fewer pixels than the screen has, for old computers. If level 0 is under 14 frames a second twice, the page stays on the still image with tappable spots. Cost is nearly all per pixel, the sea most of all: measure on a real graphics chip (Chrome with `--use-angle=d3d11`), not SwiftShader.
- Drawing less (2026-12-31): `lighten()` welds each place's still pieces into a few meshes at the end of setup (about 970 draw calls a frame became about 240). Anything that moves must be in its `dyn` list or it gets welded in place. Merging is by place so off-screen places are skipped whole. Thin pieces go in their own meshes, which `sizeCull()` hides under about a pixel. The 26 buoys are instanced (`BUOYS.draw`, lamp brightness in `BUOYS.lamp`).
- Levels 0 and 1 also simplify the scene: `loU` switches off surface detail and sea ripples, the sea uses a mesh with a quarter of the triangles, small plants and thin pieces cast no shadows, and shadows redraw every second or third frame.
- Surface texture: `surfTex`, one 512 pixel texture painted in code, holds wood, cloth, granite and plaster in its four channels. `surfDetail` picks by surface number: 1 plaster, 2 wood, 3 stone, 4 terracotta, 5 cloth, 0 none. Furniture is tagged with `WD()` or `CL()`; house props are guessed from colour by `clsOf`, or named with `as(colour, number)`.
- Time of day: the visitor's own local time, in real time; a slider shifts it. A slow spin stops on any drag, pinch, scroll or arrow key.
- Places, in content.js: outdoor lounge (Podcast), movie screen (Video), fire pit (Voice), shed (Tools), clock tower (About), beach chairs (Contact). Each sparkles and opens a card. Empty fields are hidden from visitors; add #draft to the address to see what's missing.
- **Sparkles are for the important things** (Dave's rule). Easter eggs are entries in HOT marked `egg:true`: tappable, but with no sparkle, no hover label and no pointer cursor.

Features (each one Dave asked for):
- **Speedboat** at the end of the dock: a first-person ride with a throttle slider and a steering slider. Both stay where they're left; a double tap on a slider centres it. Momentum physics, grounding on real sea-floor depth, 26 buoys at 84 units with a current turning you back and a hard limit at 90. Drag to look all the way round; a double tap recentres. Sounds: engine.mp3 (pitch and volume follow the throttle) crossfading with idle.mp3 in Neutral.
- **Gulls**: four, using seagull.glb. They wander, then perch on dock pilings, the chimney, palm tops, the weathervane (facing into the wind), buoys or sandbar spots found at load. They stand 8 to 33 s, then take off. Standing pose in GPOSE: wings folded, added pink legs, matched to Dave's herring gull photo. Code gotcha: the animation mixer only rewrites a bone when its own result changes, so gullPose restores the base quaternions before each mixer update; without that, the heads spin. gulls.mp3 holds seven calls, louder the nearer the bird.
- **Ride a gull** (Easter egg): tap near any gull to see from just above its head. The ridden bird is hidden and silent; Dave didn't like its calls up close. The view leans the same way as the bird's bank, at half its angle. wind.mp3 rushes louder and brighter with speed; flap.mp3 bursts play as it beats down to land. From a gull's view, tapping a place, the boat, the grill or the chest exits the ride and then does that (`exitBird(then)`).
- **Gas grill** (Easter egg) on the fire-pit terrace: the lid opens with lid.mp3 and the meat sizzles (sizzle.mp3). Tapping a hot dog sends a gull to steal it, with loud cries through a compressor. The sizzle stops at once if you leave for a gull or the chest (`sizzleOff`).
- **Treasure chest** (Easter egg), half buried on sandbar 2 (`BARS[2]`), glowing verdigris. Tapping it drops the camera into the chest and through a hyperspace tunnel into the star dimension (`starScene`, with its own camera, swapped into the RenderPass). A vast gull made of starlight floats there: the same model and skeleton with an additive glow shader, sparkles inside and star dust from its moving surface, brightening with its voice. It praises Dave nonstop: line 1 first, then the other eleven shuffled. On leaving it says the goodbye line, which finishes over the island. The voice runs through a code-made reverb (wet about 8 dB under dry) and a low drone plays.
  - Voice: ElevenLabs "Elariel X - Epic Ethereal Queen" (voice_id ksryVoNAGZT8GxWCTiVm), model eleven_v4. star.mp3 is twelve lines cut from one take; their starts and lengths are in `STAR_LINES`. bye.mp3 is "Oh, fine. I guess I'll see you later." To change one line, regenerate just that line with the same voice and model, then splice it in and update `STAR_LINES`. Cost so far: 786 credits (2026-12-27).
- **Fountain** in the granite pool on the top terrace. The old waterfall channel was removed at Dave's request.
- **Dock**: weathered wood painted in code (`WOOD_T`), with its UVs laid along each piece. The pilings are wet, slimy and barnacled at the waterline (`pileMat`).
- Night sea haze is computed in the sea shader (uFogC, uFogNF). At night the far water's sky reflection fades out beyond 40 to 100 units.

Sounds: sea.mp3 (keep this exact file; Dave reverted a re-encode), engine.mp3, idle.mp3, ground.mp3, gulls.mp3, lid.mp3, sizzle.mp3, flap.mp3, wind.mp3, star.mp3, bye.mp3. All come from Dave's freesound recordings except the two ElevenLabs voice files. The audio context is recreated if it goes stale; anything holding audio nodes must be reset in that code path (search for `old.close()`).

## Visit log and privacy

- visit.js sends one report when the visitor leaves, with events like live, card, ride, grill, hotdog, bird and chest. To log a new trick, add `track('id', detail)` in the site's code and, optionally, a wording line in LABELS in tracking/worker.js.
- The alerts give city, region, country, network and time. Dave approved that level ("city/state/time/network are fine"). No cookies, names or network (IP) addresses are kept. Visitors sending Global Privacy Control or Do Not Track are not logged.
- If what's logged changes, update privacy.html and its date. The policy is linked under the gull credit in the help (?) panel.
- **Never commit the ntfy topic name.** It's a secret in the Worker's settings. The repository will be public if it's hosted on free GitHub Pages.

## Going live (remind Dave when he has a domain)

The repository is https://github.com/etlerd/island (public). Pages publishes it at https://etlerd.github.io/island/ until he has his own domain. Pages serves only static files, so the alerts still need the Cloudflare Worker.
1. Install the ntfy phone app and subscribe to a long, secret topic name.
2. Create a free Cloudflare account. Under Workers & Pages, create a Worker from tracking/worker.js. In its Settings, add the secrets `NTFY_TOPIC` and `ALLOW_ORIGIN` (the site's address, with no trailing slash).
3. Set `TRACK_URL` in site/visit.js to the Worker's address plus `/v`. Rebuild and publish.
4. Test on his phone: tap a few things, close the tab, and check that an alert arrives.
Also at go-live:
- Done 2026-12-27: the Archivo font is hosted on the site, and privacy.html names GitHub as the host and no longer lists Google Fonts.
- Re-render the still images if the look has changed (see the posters entry below).
- On artifacts the .glb downloaded instead of loading. On normal hosting it loads fine.

## Open items

- iPhone only: a pale band at the horizon at night, seen only from a gull near the buoy line. It never reproduced in desktop tests. The last fix (no far reflection at night, no foam beyond the buoys) hasn't been confirmed. If it persists, suspect the sky sphere, which is centred on the island and seen from 84 units off centre.
- Still to come from Dave: a web résumé link (without his home address and phone), links for the four listed videos and 2 to 4 featured podcast episodes, a voiceover reel for the Voice card, and a bio paragraph and photo for About.
- Posters: re-render site/poster-*.jpg from the starting camera at 5:30 PM using site/_capture.html whenever the look of the start view changes, then update the SPOTS positions in the source.

## Code style

The source is dense, in long lines, on purpose. Keep that style. Comments say what a piece is for and why, in plain English, often naming the request it came from. Keep shared helpers (Std, B, add, C, mulberry32, texCanvas, place, floorY) rather than adding new ones.
