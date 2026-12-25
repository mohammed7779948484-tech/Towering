# «دامك جاي» - Towering Structure commercial. Handoff for the next session

Talk to the owner in Arabic (Saudi, plain). The creative work, scene, type layer and sound are finished and locked. What is left: render on this Windows PC (RTX 5070 Ti, 32 GB), check every frame, fix only real defects, deliver the MP4.

## State
- Film: 9:16, 30 fps, 55.3 s, **1659 frames**. All timing lives in `timeline.json`.
- `blender/damak_jay.blend` is built and ready. `overlay/type` (Arabic type layer) and `audio/master.wav` are final.
- `renders/storyboard-with-sound.mp4`: the whole film as one picture every 8 frames, with final sound. It is the picture reference.
- `renders/old-previews/`: two earlier, superseded cuts at about 15 pictures a second. Useful only to see the camera moving; their text, sound and staging are out of date.
- `review/storyboard/sheet_*.jpg`: the same frames as sheets.
- No complete smooth video exists yet. No frame has been rendered on Windows or on a GPU yet.

## Do this, in order (from Git Bash use `cmd //c "setup.bat auto"`; from PowerShell `cmd /c "setup.bat auto"`)
`auto` stops the scripts from waiting for a key.
1. `setup.bat auto`: downloads Blender 5.3.1 and FFmpeg into `tools/`, renders two test frames to `frames/smoke`. The log must contain `GPU OPTIX`. Open both images: frame 0 is the tap with a drop and the phone; frame 860 is the shadow price ٢٤٩.
2. `preview.bat auto`: full 540x960 film on the GPU -> `renders/preview_local.mp4`, frame scan in the log, sheets of every frame in `review/local`.
3. Look at **every** sheet in `review/local` (sheet k = frames (k-1)*40 to k*40-1) and compare with `review/storyboard`. Look closely at: 0-110 hook, 176-262 handle and hose, 330-410 units and heater, 590-640 car and collapse, 634-684 phone message, 690-740 shadows becoming ٢٤٩, 885-930 price turns solid, every cut in `timeline.json`, 1336-1350 phone landing, 1490-1550 push to the toy car.
4. Fix only real defects (see Editing), then render again. Show the owner the preview.
5. `render-final.bat auto`: 1080x1920, 192 samples -> `renders/damak-jay-final-1080x1920.mp4`, then verification. It is long: run it in the background. It resumes from the last finished frame. Each line prints the time left (`eta`).
6. Make sheets of the final (`qa_sheet.py`), look at them, and report plainly what was checked and what was not.

Stills: `tools/blender/blender.exe -b -P blender/render.py -- --gpu --preset still --frames 0,660,744,904,1064,1270,1470,1580 --out frames/stills` (these come without type and grade).

## Editing
- Text on screen: `overlay/gen.js`, then in `overlay`: `npm install`, `node gen.js`, `npx hyperframes render --format png-sequence --output out --fps 30`, `python pack.py`. `pack.py` deletes `overlay/type` first, so run it only when `out` holds 1659 files.
- Scene: `blender/*.py`, then `rebuild-scene.bat`. The .blend is generated: hand edits in it are lost on rebuild.
- Sound: `audio/mix.py`, `audio/score.py`, then `rebuild-audio.bat`.
- After a scene change delete the affected `fNNNNN.png` from `frames/preview_local` and `frames/final`. Existing frames are never overwritten.
- `verify.py` may list flicker at planned hits, and stillness is intended in the price hold. Look at the frame before calling it a defect.

## Rules that must not break
- Price is exactly ٢٤٩ ريال شامل الضريبة. The digits read 2, 4, 9 from left to right.
- Up to 3 small repairs from the set list, labour only, 45 minutes of repair labour at most. Cleaning up to 4 split units. Visible inspection of the plumbing and the water side of the heater. Short photo report on WhatsApp. Parts are not included.
- Guarantee, word for word: «أي ريال زيادة بدون موافقتك المكتوبة، الزيارة مجانية.»
- First 30 homes or 14 days from publication, whichever is first. One visit per home. Riyadh. WhatsApp 0539963335.
- Never mention when or how payment is made. No invented prices, discounts, deadlines or claims.
- The logo file is used as it is. Its joined "UR" is how the official file is drawn.
- Do not publish the ad and do not spend credits without the owner's word. No API key is needed for any of this work, and none belongs in this folder.

More: `docs/تقرير-الجودة.md` (what was checked), `docs/نصوص-الإعلان.md` (copy and caption), `docs/التراخيص.md` (licences).
