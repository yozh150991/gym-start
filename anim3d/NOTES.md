# Exercise animations — working notes (kept for continuity)

## Pipeline (all paths absolute, python always with -I)
- Model data: `python3 -I prep.py /home/claude/work/ext2/bp3d/assets/BodyParts3D_data /home/claude/work/an` → model.npz/json (~4.5 min)
- Blend:      `python3 -I build_an.py /home/claude/work/an` → anat.blend (~1.5 min)
- Seated row: `python3 -I scene_an.py anat.blend OUTDIR p1,p2,... SAMPLES main [OPT json]` (≈60 s/frame, 640x420)
- Other exercises: `python3 -I ex_an.py anat.blend OUTDIR EXNAME p1,p2,... SAMPLES [OPT json]`
- Rest-pose checks: `rest_an.py`, `audit_an.py blend OUT samples az_list z_list R [flag] [tx ty]`
- Frames → video: composite each frame over bg.png, sequence = 41 fwd + 6 hold + 72-step eased return + 4 rest,
  `ffmpeg -framerate 25 … libx264 -crf 22` (MP4) and 12.5 fps palette GIF. See assemble.py.
- ps41.txt = 41 eased p values.

## Model state (Dec 8)
- Muscles: voxel remesh per part (clean), under-layer core, new shorts shell, body under shorts deleted,
  muscle ends fade (alpha via `cuff` attr) over hand/foot skin, toe clefts, breathing Displace modifier `breath`.
- Known leftovers: no finger creases (hand skin mesh too coarse), shin bone still a smooth strip,
  small dark step at front of ankle, one 2 mm pit on right hamstring, faint line along spine.

## User (Ihor): Ukrainian, mobile, short answers. Never commit to repo; deliver files in chat.
## Exercise list (plan): row (done) + lat pulldown, leg press, chest press machine, plank, face pull,
   back extension, leg curl, shoulder press machine, biceps curl, triceps pushdown.
## Licence note: BodyParts3D CC BY-SA 2.1 JP — attribution needed in the app.

## ex_an.py (Dec 8, 02:05)
Exercises implemented & test-rendered OK: lat_pulldown, chest_press, shoulder_press, leg_press, face_pull,
biceps_curl, triceps_pushdown, back_extension, leg_curl, plank. Draft contact sheet sent to user.
Production: 41 frames (ps41.txt) at 24 samples → frames in prod/<name>/, then
`python3 -I assemble.py prod/<name> <name> ps41.txt "out/<Ukrainian title>"` (plank: 13 frames, mode hold).
Row final frames: q/all/main_000..040 → assemble.py q/all main ps41.txt "out/Тяга нижнього блоку сидячи".
- 03:00 DONE+sent: row (final), lat_pulldown. Next in order: leg_press, chest_press, plank(13 frames, hold), face_pull, back_extension, leg_curl, shoulder_press, biceps_curl, triceps_pushdown. Use: python3 -I prod.py <name> 9 (repeat until 41), then assemble.py.
- DONE+sent: leg_press.
- DONE+sent: chest_press. plank uses ps25.txt + assemble mode hold2.
- DONE+sent: plank.
- DONE+sent: face_pull.
- DONE+sent: back_extension (caveat: erectors hidden, figure small).
- DONE+sent: leg_curl.
- DONE+sent: shoulder_press. Remaining: biceps_curl, triceps_pushdown.
- biceps_curl + triceps_pushdown re-posed with pinned elbows (06:50); biceps frames re-rendering from scratch.
- DONE+sent: biceps_curl (v2 pinned elbows). Remaining: triceps_pushdown only.

## Face redo (Dec 8, 08:45) — user unhappy with face, asked for full redo "like references"
- Reference: /mnt/user-data/uploads/fc4dfdc6-image.jpg (grey masculine face, buzz cut, strong jaw, low straight brows).
- New head = variant M7 in /home/claude/work/r3d/variants.json (human_M7.blend, joints_M7.json); build.py got BROW param + nose-tip fix.
- prep.py: shorter hair strands, head skin fades under jaw line (JAWK,JAWM, hcuff), baked shadow under jaw (seam), neck tuck only by neck weight.
- build_an.py: darker skin, less SSS, greyer sclera. Fast previews: face_prev.py (clay, MakeHuman blend), face_final.py (final model).
- anat.blend NOW has the new face. All videos in out/ (row + 9 exercises) still show the OLD face → need re-render after user approves.
- triceps_pushdown production was stopped at 8/41 (old face) — discard prod/triceps_pushdown and re-render.
- Comparison sheet sent: out/Нове обличчя - порівняння.png. WAITING for user approval before re-rendering everything (~7.5 h).
- 09:35 User shared artifact "3D-референс голови" (slug ba191598-32d4-498a-9860-5aa05b0ab55f, his own, MakeHuman-based head with skin/eyes/brows/lashes/hair meshes + textures).
  Files copied (data only) to /home/claude/work/ext3/headref/. Decoder+renderer: headref_view.py (pos f32 mm Y-up, uv u16 norm with v flipped, idx u16). Awaiting his decision on using it as the athlete's head.
- 10:00 User chose: use HIS reference head (artifact) with NATURAL skin colour, and adapt body to it. DONE in anat.blend:
  prep.py head block now loads /home/claude/work/ext3/headref (HS=1.22, HZ0=1408, HY0=-73.2), parts 'head skin/eyes/brows/lashes/hair' with attrs tex,uvx,uvy;
  build_an.py: UV layer 'uv', image textures (packed), alpha cut-outs, no AO on textured head, hands/feet skin tone meta['skin_rgb']=[0.68,0.36,0.24].
  Backups of the previous own-face state: prep_bak_M7.py, build_an_bak_M7.py, anat_M7.blend.
  Approval sheet sent: out/Голова з твоєї моделі - на спортсмені.png. WAITING for approval, then re-render ALL 11 (row + 10 exercises) — prod/ frames are stale (old face): delete prod/* and q/all before re-rendering.
- 10:40 User asked to compare our muscles with Z-Anatomy. Cloned https://github.com/Z-Anatomy/models-of-human-anatomy (read-only) to /home/claude/z-anatomy/…, unzipped template to /home/claude/work/ext4/za (Startup.blend 307 MB, CC BY-SA 4.0, derived from BodyParts3D).
  Rendering the whole blend gets the process killed; working path: za_export.py (muscle meshes → za/za_muscles.npz, 481 objs, 0.98M verts, world coords m, height 1.70) + za_render.py (neutral render, rest_an cameras).
  Finding: Z-Anatomy meshes keep sculpted fibre relief and sharp edges, natural slim build, but have gaps without bones/fascia; ours are bulked, closed, smoother/"inflated" with painted stripes. Sent 2 comparison images. Offered to rebuild our muscles from Z-Anatomy meshes — awaiting answer.

## Z-Anatomy muscles (migration done, 2026-12-08)
- prep.py now takes ALL muscles from za/za_muscles.npz (uniform scale 0.9685, offset (0,-97.8,-11.2) mm), no voxel remesh; grow along smoothed normals (INFL-0.5). Bones/joints/hands/feet/fillers/core/shorts unchanged. Backup of the old state: prep_bak_bp3dmuscles.py, anat_bp3dmuscles.blend.
- Trapezius names swapped in the loader (Z-Anatomy "ascending" = upper fibres) so tokens keep the anatomical meaning.
- tri_samples() used for core and shorts voxelisation (larger triangles).
- New "layer order" pass before seams: deep parts pushed 5-7 mm under trapezius/deltoid/pectoralis major/latissimus (fixed grey patches through the lat when the arm reaches forward). Do NOT raise lat/trap INFL (rolls on the back).
- build_an.py: seam darkening 0.35 -> 0.18 (sculpted borders are jagged).
- All ex_an/scene_an activation tokens verified against the new names.
- Stills sent: out/"Нові мязи Z-Anatomy - до і після.png", "... - у вправах.png". Videos NOT yet re-rendered (prod/* and q/all are stale: old face+muscles).

## 2026-12-08 (later): fixes after user's "так + поправити", collision check, FINAL RENDER IN PROGRESS
- User approved the new look and asked: fix leftovers as far as possible + make sure hands / machine parts never pass through the body.
- prep.py: zmesh(i,grow,nm) smooths frayed ends (neck muscles NECKSM, quads below z 525) and un-folds growth; layer-order push is smoothed + un-folded
  (flipped faces 14586 -> 5360 = source-mesh level); chest fascia strip recess 12 -> 7; neck skin edge higher at the back (tb_ blend, +55 mm). Backup before: prep_bak_za1.py.
- collide.py (exec'd by ex_an.py / scene_an.py with OPT {"check":1}, no render): machine parts vs body verts, thin parts vs core volumes (ray parity),
  forearms/hands vs core_ax/core_leg*/head/pelvis hull. Run: python3 -I ex_an.py anat.blend chk EX 0,0.25,0.5,0.75,1 24 '{"check":1}'.
  All 11 exercises report clean after: biceps_curl (spine 4, elbow (0.022,-0.025), th 24..138), triceps_pushdown (spine 16, elbow x 0.03, th 108..12),
  back_extension (pad D*0.15 FN*0.212, hands y -0.295), seated row elbow pole x 0.40. Backup of old poses: ex_an_bak_za.py.
- ex_an.py OPT extras: camd [[dx,dy,dz],lensfactor], hide [name parts].
- prod.py now also renders 'seated_row' (scene_an main view) into prod/seated_row/seated_row_NNN.png.
- RENDER ORDER (41 frames each, plank 25 with ps25.txt): seated_row, lat_pulldown, leg_press, chest_press, plank, face_pull, back_extension, leg_curl,
  shoulder_press, biceps_curl, triceps_pushdown. After each: assemble.py prod/EX EX ps41.txt "out/<укр назва>" [plank: ps25.txt hold2] and send MP4+GIF.
  Old prod/ and q/all were deleted (stale).
- 2026-12-08 evening: ALL 11 videos re-rendered with new head + Z-Anatomy muscles + collision-clean poses and sent (out/*.mp4, *.gif). Frames in prod/EX.
  Known leftovers: calves/knee look ribbon-like at deep knee flexion (leg curl end, leg press start); back extension hands stick out in front of chest; erectors barely visible in back extension.
  Next: integration into the app (deliver files, never commit) + attribution BodyParts3D (CC BY-SA 2.1 JP) and Z-Anatomy (CC BY-SA 4.0).

## 2026-12-08 evening: back extension redo + APP INTEGRATION (mod v56)
- User: "так + [гіперекстензія: кисті стирчать, розгиначі не світяться]" -> interpreted as: integrate videos into the app now + fix those two; knee flexion NOT redone.
- ex_an.py: activate(prim,sec,through=...,tdist,tlev) = see-through glow (superficial verts within tdist over the listed deep muscles, z<1.33, lying behind them);
  back_extension uses it for erectors; arms crossed on chest (right forearm on chest, left over it, wrist flex OPT wf=40, y offset grows when bent). Collision check clean.
  Re-render of back_extension in prod/back_extension (resumable: python3 -I prod.py back_extension 8) -> assemble -> out/Гіперекстензія.mp4/.gif -> copy to app/site/anim/back-extension.mp4.
- App working copy: /home/claude/work/app/site (git archive of repo HEAD e3cafaf after pull; NEVER commit, deliver files in chat).
  Changed: index.html (mod v56 appended before final </script>, source in /home/claude/work/app/mod56.js; one _T55 entry), service-worker.js (CACHE v56, ANIM cache),
  HANDOFF.md (v56 notes), new anim/*.mp4 (11 files, ASCII names). Tests: /home/claude/work/app/t1.py, t2.py (headless google-chrome via playwright) pass.
- IMPORTANT finding: app's built-in plan is bench, latpull, incline, row, hyper, plank (A) / + birddog (B). No animations exist for bench, incline, birddog.
  face-pull, shoulder-press, biceps-curl, triceps-pushdown, leg-press, leg-curl, chest-press show only for library exercises / alternates.
- Deliverable: zip with index.html, service-worker.js, HANDOFF.md, anim/ (send after back-extension video is final).

## 2026-12-08 night: BATCH 1 of new exercises (user: "продовж ... по 10 вправ до досягнення тижневого ліміту в 80%")
- I cannot see the weekly limit; told user to write "стоп". Batches of 10; send each video when done; then add to app PR #4 (branch claude/v56-3d-animations in /home/claude/gym-start).
- New exercises live in ex_more.py (exec'd by ex_an.py): bench_press, incline_press, db_bench_press, db_incline_press, bird_dog, glute_bridge, dead_bug, side_plank, db_row, bent_row.
  Helpers: barbell(), dumbbell(), place(), flat_bench(x=), incline_bench(), press_pose(), rack(), floor_mat(), flat_hand(), supine().
- prev.sh EX "p,p" [samples] [opt] -> b1/EX_prev.png ; batch.sh EX "Укр назва" ; queue1.sh renders the rest of batch 1 after bench (logs prod/bench.log, prod/queue1.log).
- Model fixes tonight: prep drops small under-layer islands (core_ax pieces under the adductors made a rubber strap at bent hips) -> ALL 11 earlier videos may show that strap in seated/bent-hip poses (leg press, chest press, shoulder press, row, lat pulldown?) -> consider re-render.
  prep saves model.npz['upid'] (muscle under each shorts vertex); build_an tints shorts dark red where act; ex_an.activate copies act to shorts via upid (glute work now visible).
- collide.py also has stretch(), detached() (noisy, not used), inbox().
- 2026-12-09: BATCH 2 done (superman, smith_incline, close_pulldown, assisted_pullup, leg_extension, lateral_raise, back_squat, romanian_deadlift, db_lunge, calf_raise) in ex_more.py; rendered with rend.sh (foreground 9-frame slices — background jobs die at 2h / env restarts).
  Batch 1 + 2 pushed to PR #7 (branch claude/v56-3d-animations, 31 animations in anim/). PR #4 already merged by user.
  Next batch candidates: hip thrust, deadlift, pec deck/cable fly, seated cable row variants, shrug, hammer curl, skull crusher, cable crunch, hanging knee raise, goblet squat.
- BATCH 3 (in ex_more.py, all collision-clean): hip_thrust, deadlift, pec_deck, db_shrug, hammer_curl, skull_crusher, floor_crunch (cable crunch dropped: rope always crosses the head), hanging_knee_raise, goblet_squat, chest_supported_row.
- BATCH 3 done and pushed to PR #7 (41 animations total). User feedback fixed: hanging_knee_raise (hands didn't reach bar -> body solved up to the bar, bar r 0.0125),
  back_squat (bar through fingers -> arm(..., bar=axis, curl=(0.85,1.05,0.75)) open ring grip), skull_crusher (elbow pinned; palm direction -f x X to avoid 180° wrist flip -> bar flipped vertical).
  arm() has new params bar= (knuckle line along bar). Jump scan: numpy diff of prod/*_seq/flat frames — all clean now.
  Known: other barbell exercises use the old tight fist (fingers may cut through the bar slightly) — offered to re-render.
- 2026-12-09 afternoon: GRIP FIX for all gripping exercises (user: "Спершу виправити хват"). arm(): default curl for grab = CURL_RING (0.5,0.55,0.45), sq ignored, grip() returns channel centre (GOFF [-0.010,-0.006] in hand frame); bar= aligns knuckle line;
  all bars/handles radius 0.009-0.0095; scene_an.py same. collide.py strict 4 mm for hands on thin objects (<45 mm). Diagnostics: OPT hole (fist_hole), ka.
  Re-render queue: regrip.txt, run ./qslice.sh repeatedly (one ~9-frame slice per call; regrip_done/ marks finished; prod2/ marks started). Then copy to gym-start anim/ (names in index tables) and push to PR #7.
- Thumb fix (user screenshot: thumb tip through the bar): in RING mode thumb tip target sits >=26 mm from the bar axis, thumb joint pole away from the bar. Squat rack moved behind lifter (bar went through posts).
  collide.py: PROP check (bars/handles vs other equipment). OPT camhand=[dx,dy,dz] renders a close-up aimed at the left fist.

## Grip v3 (2026-12-09 evening) — user approved b1/gr14.png
- Anatomical power grip: FT joint flexion from a straight finger (rest curvature subtracted), defaults index[47,72,38] middle[51,76,42] ring[53,78,42] little[55,75,41] (CT data 10/60 mm cylinders, scaled 0.85 to this mesh).
- All bars/handles radius RB=0.015 (was 0.009/0.0095). Bar axis fitted inside the curl (_fit_bar: fingers + palm), cached FITC.
- Thumb goes round the open side of the bar (opposite arc to fingers), tip near index/middle base, slack slides tip along ka; RT=RB+0.015.
- Wrist radial/ulnar deviation (devmax 40) so knuckle line follows bar= axis.
- scene_an.py (seated row) has the same grip. ex_an OPT save:<path> writes a posed .blend (sent user share/grip_bench.blend, old grip).
- Re-render queue restarted: qslice.sh now uses regrip3_done/ and prod3/.
- 2026-12-10: KNEE WEIGHTS FIX. Skin+muscle thigh/shin blend was centred 6-12 cm below the knee joint (calf dragged with the thigh -> looping bands in deep flexion). tools/fixknee.py re-centres it (smoothstep -0.04..+0.04 m around shin head, pure thigh/shin vertices only). anat.blend now = fixed (backup anat_bak_knee.blend). If anat.blend is ever rebuilt from build_an.py, run tools/fixknee.py after. Elbow/ankle checked with tools/jointw.py: fine.
- leg_curl: knees/shins apart (lcx 0.05, lcs 0.06), flexion max 98 deg. leg_extension: foot = sd x X + 0.35 sd (toes forward), pad 0.09 up the shin.
- 2026-12-10: leg_curl + leg_press fixed handles were vertical with the knuckle line across them (hand through the post). Now horizontal along y (bar=(0,1,0)), posts at the far end.
- 2026-12-10: arm(via=, roll=) added. bird_dog raised arm: swing via chest-forward + roll -90*e (humeral external rotation), palm down -> no twisted shoulder/forearm. Same trick may help other overhead arms if they look twisted.
- 2026-12-11: skull_crusher: forearm was twisted ~160 deg the WRONG way (extra supination past the supinated rest pose) -> rope-like forearms. pronfix (only skull_crusher, OPT default 0) flips to pronation side, clamps at pronmax 172; EZ bar (angled grips ezd -28 deg, ez* cylinders replace straight bar) cuts needed pronation to 161-172. arm(hinge=) exists but off (hinge was already aligned, ~7 deg). tools/twscan.sh compares twist.
- 2026-12-11: pipeline + model + RULES.md pushed to repo: PR #8, branch claude/anim3d-pipeline, folder anim3d/ (worktree /home/claude/gs-pipeline). KEEP IT IN SYNC: after changing scripts/model, copy to /home/claude/gs-pipeline/anim3d and push. Paths are now relative (AN_DIR or script dir); headref -> symlink to ext3/headref.
- 2026-12-11: batch 4 (in app as 'партія 5'): push_up, pull_up, dips, overhead_press, db_shoulder_press, db_fly, reverse_fly, barbell_curl, inverted_row, lying_leg_raise (b4.txt, b4slice.sh). _bisect/_shmid helpers in ex_more. PR #7 now 51 animations, ANIM v3.
- 2026-12-11: FIX6. (1) Shoulder lump with arm overhead = dual-quaternion skinning bulge (up to 11 cm). anat.blend got vertex group 'dqs' (tools/shlbs_group.py, backup anat_bak_shlbs.blend); ex_an.shoulder_lbs() adds 2nd armature modifier armDQS (DQS, multi-modifier, group dqs) over LBS 'arm'; render-only (show_viewport off unless check/bulge/save). Default ON (OPT shlbs). OPT bulge measures DQS-vs-blend skin offset. (2) Forearm twist: push_up/mountain_climbers/bird_dog support pdir (0,1,0)+pronfix; chin_up via chest-forward + pole (0.35,-1,-0.4); close_pulldown via + roll -30*(1-p), cpclav 25; bird_dog raised arm roll +90*e (was -90: twist 273 clamped); dead_bug overhead arm via. tools/twcheck.sh = mandatory gate (OPT dry = pose only). Re-rendered 13 (fix6.txt, f6slice.sh, f6_done/): push_up chin_up close_pulldown bird_dog dead_bug lat_pulldown pull_up assisted_pullup hanging_knee_raise overhead_press db_shoulder_press shoulder_press superman. PR #7 commit ebee132, ANIM v4. Videos NOT re-rendered but with moderate (3-4 cm) bulge: skull_crusher, db_fly (+ others not measured).
- prod.py timeout gotcha: if a slice is killed, frames sit in prod/EX_tmp as EX_000.. = missing frames in order; move them before the next slice (next prod.py wipes _tmp).
- 2026-12-11: batch 5 done (app 'партія 6', PR #7 ea47ba7, ANIM v5, 61 videos). Changes: twcheck audit of all 60 exercises -> pronfix on triceps_pushdown, plank, glute_bridge, side_plank, db_row, bent_row, romanian_deadlift, hip_thrust, deadlift, lying_leg_raise, seated_calf_raise, close_grip_bench, front_raise, sumo_deadlift; pdir (0,1,0) for db_row L / side_plank R; back_squat+good_morning roll sqroll -35. hip_thrust NOT re-rendered (only 3-7 deg over). fix7.txt/f7slice.sh queue = 10 videos to re-render. russian_twist: palm_gap + cup_ball (ex_an.py). collide.py: hard props (ball/dumb/db/kettle) hand tolerance 4 mm. step_up camera side-on; seated_calf_raise post beside seat (cpy) + side camera. OPT hb: body hidden in viewport while posing (render identical, dry checks 30x faster).
- 2026-12-11 evening: fix7 queue done (10 videos) + mountain_climbers v3 -> PR #7 bd5a67d, ANIM v6. Mountain climbers: v1 swapped both legs through the air (24 cm lift); v2 alternated legs but used an ankle target + IK -> knee flipped onto the mat then up into the torso (hingeoff 54 deg) as the foot passed under the hip; v3 = joint angles (hip 130, knee 140 leading as 1-(1-k)^2, abduction 12k+18sin(pi k), pike 9k+9sin(pi k) deg about the shoulder line). OPT jdbg 1/2 prints joint heights / knee+ankle angles + hingeoff. Shorts look like a disc at the hip in deep flexion (pre-existing shorts skinning; not fixed).
- 2026-12-11 night: batch 6 (app 'партія 7', PR #7 4c226af, ANIM v7, 71 videos) in NEW FILE ex_b6.py (exec'd by ex_an.py after ex_more.py): seated_leg_curl, cable_crossover, split_squat_db, thigh_abductor/thigh_adductor (_hip_machine), preacher_curl (EZ, sgn*EZD for curls), concentration_curl (lean solved so |shoulder-elbow|=upper arm; low bench 0.40 because this model's legs are short: thigh 0.406, shin 0.355; clavicle depression 20), straight_arm_pulldown (roll +20 keeps pronation <172), reverse_crunch (lower body rolls about spine2 head, spine2 counter-rotated), smith_squat (pelvis y bisected so the bar stays on one vertical line). Queue b6.txt/b6slice.sh.
- 2026-12-12 night: user review fixes -> fix8 queue (split squat front foot + bench, preacher pad normal, smith depth/feet, upright-row elbows, knee hinge in back/goblet/sumo/leg press/good morning) -> PR #7 3b9d44b ANIM v8. leg() hinge alignment now DEFAULT (OPT leghinge 1). New diagnostics: OPT edbg (elbow elev/flex), jdbg 1/2. Batch 7 in ex_b7.py (all ex_b[0-9]*.py auto-exec'd); arnold_press uses explicit tw (radians!) for a monotonic forearm; db_upright_row light dumbbells; cable_crunch rope routed past the head to a knot toward the pulley; rope_overhead_ext rope drapes over a point behind the head; hack_squat rails parallel to the back pad (descent = down the pad toward the platform).
- 2026-12-12 ~04:30: fix9 (goblet grip via cup_shape/palm_dist + thumbs; thigh roll cap hingemax 30) -> PR #7 c6ca068 ANIM v9. Batch 7: arnold, upright row, cable crunch, glute kickback, incline curl rendered; calf_press_lp at 18/41 (slice interrupted by a restart; frames in prod/calf_press_lp), then rope_overhead_ext, db_kickback, db_pullover, hack_squat.
- 2026-12-12 morning: batch 7 done (app 'партія 8', PR #7, ANIM v10, 81 videos).
- 2026-12-12 day: fix10 (user review): sumo — knee_over_toes() helper (ex_an.py) picks the IK pole per frame so the knee sits over the toes (fixed pole: knees past the feet at the bottom, -20 deg inside on the way up); hingemax 60 for sumo; top pelvis 0.775 (0.80 lifted feet 2 cm); camera front three-quarter (side camera made the near thigh a blob = the 'disappearing muscles'). Goblet: gb_cy 0.29, close_fingers(), front camera. rope_overhead_ext rebuilt as high-pulley version (straight cable; low pulley needed a mid-air bend). db_pullover: po_a0 85 / rng 80, OPT shr [0.06,0.13] (custom linear zone; rebuilds the dqs group at load). hack_squat: hk_s0 0.07. New diagnostics: OPT thick, rolldbg, jdbg 2 TORSO line. Queue fix10.txt / f10slice.sh / f10loop.sh (runs until all done).
- 2026-12-12 ~11:30: user: sumo muscles still vanish and JUMP. Root cause: leg() hinge sign test (n.lx>=0) chose the mirror knee whenever the needed roll passed 90 deg; sumo needs 82-108 -> roll flipped +-87 mid-lift (quads snapped ~120 deg) and before that the thigh was rolled toward the mirrored knee (quads facing back/in) -- also what the earlier '76 deg collapse' really was. Now: fixed hinge orientation (vt x vs = local +x at rest), blend to 'kneecap at toes' below 8 deg knee flexion; knee_over_toes blends its pole to toe-dir-square-to-hip-ankle-line below 45-65 deg (search has no solution there). Sumo hingemax 180, roll -108 -> -34 continuous. OPT hdbg prints need/applied roll per frame; OPT hingeref legacy = old rule. Other exercises keep cap 30; they only differ where the old rule picked the mirror (|need|>90) or with a near-straight knee.
- correction: the 'kneecap at toes below 8 deg' blend broke lying exercises (superman/bird_dog/side_plank rolls jumped) -> removed; below 3 deg knee flexion the legacy sign choice is kept. tools/hgcheck.sh (new vs legacy, FLIP/MIRROR flags) over all 80 exercises: only sumo was affected.

- 2026-12-12 ~13:30: fix10 done: sumo (v3), hack_squat, goblet_squat, rope_overhead_ext (stack sign fixed: L-L0), db_pullover -> PR #7 2b7e0a9, ANIM v11. Loop killed at the 2 h background limit mid-slice: moved prod/db_pullover_tmp frames 000-004 to 009-013 by hand, resumed.
- 2026-12-12 afternoon: batch 8 in ex_b8.py: rope_pushdown, rope_hammer_curl, low_cable_crossover, one_arm_pulldown, db_rear_lunge, front_squat (clean grip via wrist + cup_shape), kb_swing (kettlebell() prop, _place_axes), tbar_row (landmine), farmers_walk (gait cycle, pswalk.txt, assemble cycle3), box_jump (keyframes p 0..2, psbox.txt, assemble seq33). Queue b8.txt / b8slice.sh / b8loop.sh. assemble.py: modes cycleN, seqK.
- 2026-12-12 ~16:00: batch 8 done (app 'партія 9', PR #7, ANIM v12, 91 videos). front_squat re-rendered after user review (bar was in the palm, fingers over the top, elbows out). box_jump assembled seq33x2. Background loop hit the 2 h limit; finished with foreground slices.
- 2026-12-12 evening: batch 9 in ex_b9.py (app 'партія 10', PR #7, ANIM v13, 101 videos): rope_sa_pulldown, cable_rear_delt_fly, incline_hammer_curl, preacher_hammer_curl, reverse_grip_pulldown, alt_hammer_curl (ps48c.txt, cycle2), barbell_lunge, standing_rope_crunch, kb_thruster (keyframed cycle, cycle2), kb_row_2arm. Queue b9.txt / b9slice.sh, rendered in foreground slices (timeout 580 ./b9slice.sh 17).
- 2026-12-13: batch 10 in ex_b10.py (app 'партія 11', PR #7 0ba296b, ANIM v14, 111 videos): db_curl, bodyweight_squat, db_bent_row, db_rdl, barbell_shrug, vbar_pushdown, reverse_barbell_curl, bench_dips, pallof_press, single_leg_glute_bridge. Queue b10.txt / b10slice.sh (foreground slices, timeout 580 ./b10slice.sh 21). User review: db_curl jerk at the bottom (lateral offset on an out-of-reach target -> forearm direction from the elbow; new tools/flexcheck.sh), bench_dips (palm flat on the bench via palm_dist + fingers over the edge, heels with toes forward-up), pallof_press (stack pre-lifted pp_pre 0.12). Self-found: db_rdl camera cut the head; bench_dips sat on the bench (pelvis BE-0.25) and twist JUMP (pdir (0,1,0)); collision fixes for bells/bars in thighs, forearms in ribs, pallof hands in chest (pp_f 0.28).
- 2026-12-13 afternoon: user review round 2 -> bench_dips v3 (body height from arm chord: elbow 8->95 deg; wrist height over the pad measured once with bent elbows; legs straight on the heels, knee 10->29 deg, hips drift 4.5 cm back under the pad edge; PR #7 2f99ead, anim-v15) and pallof_press v3 (pp_reach 0.34 = elbow ~11 deg at the end; camera front three-quarter from the tower side; PR #7 265c8ab, anim-v16). ex_an.py: OPT y0dbg prints Y0/ZH (Y0 = -0.0923, ZH = 0.8208) for absolute OPT cam values.
- 2026-12-13 evening: batch 11 in ex_b11.py (app 'партія 12', PR #7 d048eb6, ANIM v17, 121 videos): standing_db_tri_ext, ez_curl, incline_push_up, air_bike (ps64c cycle2), db_step_up, barbell_upright_row, barbell_glute_bridge, ab_roller, kb_sl_deadlift, db_side_bend (ps64c cycle2); app alias Seated_Dumbbell_Press -> db-shoulder-press. Helpers in ex_b11: _bis (bisection that returns x; _bisect returns None), _chord, _arm_len, _flat_palm(bar=). Queue b11.txt; b11run.sh keeps rendering 12-frame slices across exercises for ~400 s (timeout 590 ./b11run.sh 400). tools/twcheck.sh now runs each p separately (last arm() call). Shorts still balloon in deep hip flexion (air_bike, as in reverse_crunch/dead_bug).
- 2026-12-13 night: batch 12 in ex_b12.py (app 'партія 13', PR #7 e45dd3e, ANIM v18, 131 videos): db_squat, sit_up, push_up_wide, push_up_close (shared _push_up_var), db_floor_press, seated_db_curl, seated_lateral_raise (_seated helper), alt_db_curl (ps64c cycle2), reverse_pushdown, reverse_bent_row; alias Incline_Push-Up_Medium -> incline-push-up. Review fixes re-rendered: ez_curl, db_step_up, barbell_upright_row, barbell_glute_bridge (v3: pad + skin contact), push_up_wide/close. ex_b11 helpers: _skin_co, _rest_z, _bar_gap, _flat_palm(roll=). Queue b12.txt / b12run.sh.
- 2026-12-14 ~00:10: batch 13 in ex_b13.py (app 'партія 14', PR #7, ANIM v20, 141 videos): decline_push_up, db_neutral_bench / db_incline_neutral (_neutral_press), close_ez_curl, db_incline_row (prone incline pad built once), leg_pull_in, box_squat, rack_pull (deadlift kinematics from e0 0.5, plates on blocks), smith_bench, db_one_arm_press (roll -40*e). Aliases Decline_Push-Up, Incline_Dumbbell_Bench_With_Palms_Facing_In, Front_Two-Dumbbell_Raise. Queue b13.txt / b13run.sh.
- 2026-12-14 ~03:30: batch 14 in ex_b14.py (app 'партія 15', PR #7, ANIM v21, 151 videos): smith_close_bench, smith_calf_raise (_smith_frame helper), close_bb_curl, kb_sumo_high_pull, alt_kb_press (ps64c cycle2), kb_row_1arm (free hand on the thigh), rear_delt_bb_row, kb_front_squat (_kb_rack), bb_shrug_behind, jump_squat (ps64c cycle2, keyframes SQ/AIR/TOE); alias Rope_Crunch -> cable-crunch. User asked to keep going batch after batch while possible. tools/integ_app.py SPEC.json copies videos into the app, adds _A56_LIB/_A56_ALT, bumps ANIM and adds the HANDOFF note.
- 2026-12-14 ~07:00: batch 15 in ex_b15.py (app 'партія 16', PR #7 4c33e5b, ANIM v22, 161 videos): smith_bent_row, db_squat_bench, seated_rear_delt_raise, one_arm_lateral (round handle on the upright), incline_pushup_close / incline_pushup_wide (_incline_pu_var), narrow_squat, single_leg_ext, seated_leg_tuck, db_bent_row_neutral. Aliases Seated_Flat_Bench_Leg_Pull-In, Flat_Bench_Leg_Pull-In, Barbell_Walking_Lunge, Calf_Press. ex_an.py: check mode now poses with the body hidden and unhides it only for the collision pass (push-up checks went from >15 min to seconds); dry skips collisions. Queue b15.txt / b15run.sh.
- 2026-12-14 ~09:30: batch 16 in ex_b16.py (app 'партія 17', PR #7 00a7994, ANIM v23, 171 videos): standing_db_press, decline_db_press / decline_bb_press (_decline_bench, _decline_legs, _decline_press: knee and ankle rollers set every frame), bb_calf_raise (floor, rack behind), wide_bb_curl, cross_hammer_curl (ps48c cycle2), smith_ohp, smith_upright_row, plie_db_squat (palms on the sides of the top head, cup_shape), seated_triceps_press (short back pad). App: fixed 7 Ukrainian names with mixed Latin letters in i18n/exercises.uk.json. Queue b16.txt / b16run.sh.
- 2026-12-14 ~12:30: batch 17 in ex_b17.py (app 'партія 18', PR #7 c893502, ANIM v24, 181 videos): one_arm_db_bench, decline_db_fly / decline_smith_press (_decline_scene shares the decline bench, legs and rollers), smith_sldl (pelvis y solved with _bis so the bar stays on the rail line), palm_in_db_press (round handle for the free hand), tuck_crunch, cross_body_crunch (ps48c cycle2, twist about the spine bones), standing_conc_curl, two_arm_db_preacher, one_arm_db_tri_ext. Aliases Decline_Smith_Press, Stiff_Leg_Barbell_Good_Morning, 3_4_Sit-Up. Seated wrist curl dropped: with this model the forearms cannot lie on the thighs (upper arm too short for the shoulder-to-elbow gap). Queue b17.txt / b17run.sh.
- 2026-12-14 ~13:30: batch 18 in ex_b18.py (app 'партія 19', PR #7 fe2186e, ANIM v26, 191 videos): smith_shrug_behind, smith_split_squat, decline_db_tri_ext (fixed twice after review: in-line start, wrist-pinned elbow, 140 deg), one_arm_flat_fly (_free_arm_side), db_scaption, alt_db_press (ps48c cycle2), bb_side_bend / seated_bb_twist (ps64c cycle2, _bar_back_arms), hands_overhead_crunch, bb_seated_calf. Aliases Elbow_to_Knee, Bent-Knee_Hip_Raise, Rocking_Standing_Calf_Raise. Review the same day: overhead dumbbell hold fixed in seated_triceps_press and standing_db_tri_ext (anim-v25). Queue b18.txt / b18run.sh.
- 2026-12-14 ~16:30: batch 19 in ex_b19.py (app 'партія 20', PR #7 3874896, ANIM v29, 200 videos): reverse_cable_curl, cable_preacher_curl, cable_shrugs (_low_stack, _cable_upd), standing_cable_chest_press, decline_ez_tri_ext, flutter_kicks (prone on a bench, ps64c cycle2), oblique_floor_crunch (side-lying: pelvis X -90 then Y -90), db_one_leg_calf, seated_inner_curl; standing_conc_curl re-rendered (pole bias). _pin_arm(bend=, tw=) is the shared still-upper-arm helper. Aliases Triceps_Overhead_Extension_with_Rope, Standing_Bent-Over_One-Arm_Dumbbell_Triceps_Extension. Same day review fixes: decline_db_tri_ext (3 rounds), hands_overhead_crunch (roll 180), both overhead dumbbell extensions (hold). Queue b19.txt / b19run.sh.
- 2026-12-14 ~19:00: batch 20 in ex_b20.py (app 'партія 21', PR #7 26b0401, ANIM v31, 209 videos): zottman_curl (_seg twist schedule, ps64c cycle1), standing_db_reverse_curl (tw 160), drag_curl (bar follows the body front), upright_cable_row, lying_db_tri_ext, one_arm_db_upright, single_db_front_raise, one_arm_db_preacher (free arm rests on the pad), lying_rear_lateral. pull_through dropped: the rope must pass through the groin. Aliases Barbell_Full_Squat, Wide-Grip bench / decline press, Stiff-Legged_Barbell_Deadlift, Narrow_Stance leg press / hack squat, Dumbbell_One-Arm_Triceps_Extension, Standing_Bent-Over_Two-Arm_Dumbbell_Triceps_Extension, Standing_Dumbbell_Calf_Raise, Elevated_Cable_Rows. Queue b20.txt / b20run.sh.
- 2026-12-14 ~23:30: batch 21 in ex_b21.py (app 'партія 22', PR #7 3166f63, ANIM v32, 219 videos): prone_incline_curl and middle_back_shrug (_prone_incline: the lying_rear_lateral bench), lying_supine_db_curl (upper arms 48 deg down beside the bench, ls_ex 0.50 so the bells clear the ribs), incline_inner_curl (fixed tw -22: a free twist flipped to 172), front_incline_db_raise, db_incline_shoulder_raise (_clav protraction 22), side_lat_front_raise (ps64c cycle1), standing_one_arm_cable_curl, front_cable_raise (cable between the legs), low_pulley_delt_raise (right hand on the stack upright). _dhandle_upd = single D-handle + cable. tools/ck.sh filters the collision check down to real problems. Aliases Alternate_Incline_Dumbbell_Curl, Front_Barbell_Squat, Barbell_Squat_To_A_Bench, Straight-Arm_Dumbbell_Pullover. Queue b21.txt / b21run.sh (budget 250: one 12-frame slice is ~5 min on bench scenes).
- 2026-12-15 ~02:30: batch 22 in ex_b22.py (app 'партія 23', PR #7 305ea94, ANIM v33, 229 videos): standing_inner_curl, cable_one_arm_pushdown (right arm, palm up, _waist_hand), external_rotation_cable / cable_internal_rotation (_side_tower: tower beside the athlete with a carriage pulley; _rotation with tw 96; stack k 0.5), high_cable_curl (roll +70), tate_press (al 40, rng 68, short bells), alt_heel_touchers (ps64c cycle1, top-down camera), decline_crunch (_decline_scene, hands at the temples), standing_palms_in_press, seated_bent_tri_ext (hip 70). Aliases Power_Partials, Close-Grip_EZ-Bar_Press, Seated_Bent-Over_One-Arm_Dumbbell_Triceps_Extension, Overhead_Cable_Curl.
- 2026-12-15 ~07:30: batch 23 in ex_b23.py (app 'партія 24', PR #7 a9b8ac6, ANIM v34, 239 videos): front_delt_raise_overhead and bb_front_raise_overhead (via = forward from the chest), rear_delt_head_on_bench (pad built from the forehead point, rh_gap 0.075), curl_over_incline_bench (pad from the elbow, post under the pad middle, free hand cb_hd 0.30), flat_bench_cable_fly and incline_cable_fly (_low_towers, _two_handles k 0.6), lying_cable_curl (lc_t0 22: bar off the groin), seated_cable_shoulder_press, leg_lift (side camera from behind), alt_deltoid_raise (ps64c cycle1, phase shifted so the palm turns over 15 %). Aliases Lying_Rear_Delt_Raise, Dumbbell_Lying_One-Arm_Rear_Lateral_Raise.
- 2026-12-15 ~13:30: batch 24 in ex_b24.py (app 'партія 25', PR #7 168c39d, ANIM v35, 249 videos): seated_bb_behind_neck_press (_military_bench short backrest) and bb_press_behind_neck (_behind_neck_press), reverse_grip_bench, jm_press, incline_db_fly_twist, single_arm_cable_crossover (hands together th -15), cable_hip_adduction (_side_tower X=0.88 so the hand reaches the upright; cuff + cable), cable_shoulder_press, kneeling_cable_crunch_twist (ps64c cycle1, knot 0.55 so the rope clears the turned head), cable_wood_chop (per-hand palms). _side_tower got an X argument (ex_b22.py).
- 2026-12-15 ~19:00: batch 25 in ex_b25.py (app 'партія 26', PR #7 e5a2263, ANIM v36, 259 videos): standing_cable_lift (low pulley, per-hand palms, left tw 10), pallof_press_rotation (press, then a 34 deg turn of the chest with the hands following the chest frame), one_leg_cable_kickback (_cuff_upd), cable_lying_tri_ext (low pulley 1.42 behind the bench so the cable clears the head), kneeling_high_pulley_row (_kneel_tall, rope, tw 96, _clav retraction), kneeling_single_arm_row (tw 150 -> 96), bent_low_pulley_lateral (pulley to the left, cable crosses under the chest), db_tri_ext_pronated, one_arm_supinated/pronated_tri_ext (_one_arm_lying_ext).
- 2026-12-16 ~01:30: batch 26 in ex_b26.py (app 'партія 27', PR #7 4346002, ANIM v37, 269 videos): bb/smith_incline_shoulder_raise (_incline_bb_raise, _clav protraction), bent_arm_bb_pullover (via, palms toward the feet), lying_high_bench_bb_curl (prone on a 0.80 bench), straight_raises_incline (_prone_incline + barbell), zottman_preacher_curl (ps64c cycle1, turns over 14 % of the cycle), oblique_crunches (calves on a box), jackknife_situp (arm arc, tw 90), butt_ups (two-circle hip, tw 170), bb_step_ups (db_step_up legs + back_squat bar). Alias Barbell_Ab_Rollout_-_On_Knees -> ab-roller.
- 2026-12-16 ~08:00: batch 27 in ex_b27.py (app 'партія 28', PR #7 3784d61, ANIM v38, 279 videos): wide_stance_bb_squat, front_squat_to_bench (wraps EXS['front_squat'] with a bench and fs_dz 0.285), zercher_squat, bb_side_split_squat, elevated_back_lunge (_back_bar helper), cuban_press (tw 40), see_saw_press (ps64c cycle1, Arnold path + side bend), bottoms_up (_supine_legs from hip/knee angles), frog_situp, decline_oblique_crunch (torso raised 52 deg about the hips on the decline scene).

## 15.12 — виправлення після перегляду (12 відео, черга `fx1.txt`, застосунок anim-v39)
seated/standing behind-neck press, incline fly twist (v5: вертикальна дуга, камера з боку ніг), standing cable lift (v3:
прямі руки, кисті не навхрест), kneeling high-pulley rows (стійка на 1,45 м), lying DB extensions ×3 (мінімум 18°),
butt-ups (лікті на місці, `_flat_palm`, `hinge` 1), front squat to bench (хват навхрест), bottoms-up (коліна ≥8°).
Нові перевірки: `FLOOR` у `collide.py`; `HG_PS=` у `tools/hgcheck.sh`. Правила — у кінці RULES.md.

## Партія 28 (застосунок «партія 29», anim-v40, 289 анімацій)
neck_press (+ аліас Barbell_Guillotine_Bench_Press), one_leg_bb_squat, smith_one_arm_upright_row (ліва рука робоча — на боці камери),
close_grip_pushup_db (гантель стоїть вертикально, долоні +4 мм), lying_cg_tri_press_to_chin (плечі 38 → 26° до ніг, лікоть ≥18°,
v2 після скарги на ривок), incline_bench_pull, lying_cambered_bb_row (гриф з вигином 22 см, ніжки лави на самих кінцях),
seated_cg_conc_bb_curl (передпліччя по конусу — кисті на сталій відстані), smith_reverse_calf_raise (п'ятка — вісь обертання),
standing_bradford_press (цикл, кубічна Безьє спереду → над головою → за голову). Аліаси: Speed_Squats → back-squat,
Box_Squat_with_Chains → box-squat.

## 15.12 — прогін `tools/jerkscan.py` по всій бібліотеці (289), результат у `jerkscan_2026-12-15.txt`
15 підозр. Справжні зриви IK (кулак не дотягується, потім «стрибає»; видно як `grip err` > 1 см): drag_curl (старт 0.74 → 0.78),
cable_one_arm_pushdown (кінець 8° → 18°), smith_incline (хід 0.50 → 0.37), перероблено (черга `fx2.txt`, anim-v41).
Решта — зміни швидкості на межах фаз (cuban_press, zottman_preacher_curl), цикли зі зміною ніг (mountain_climbers,
farmers_walk), чергування рук (alt_kb_press) або шум рендера; `grip err` і поворот там стабільні.

## Партія 29 (застосунок «партія 30», anim-v42, 298 анімацій)
bradford_rocky_press (сидячи, як жим Бредфорда стоячи), lying_one_arm_lateral_raise (права рука на ніжці лави),
reverse_flyes_ext_rotation, lying_cg_bar_curl_high_pulley (плечі 20 → 32° до ніг, як у жимі до підборіддя), `_bar_lean`
(тіло рівне від носків, спирається на гриф: body_tricep_press, incline_pushup_reverse_grip; низькі стійки й камера збоку —
високі стійки закривали тіло), bb_hack_squat (кисті на повній довжині руки до точки за сідницями, долоні назад),
spell_caster (цикл; лікті назовні — інакше передпліччя в тулубі), cable_iron_cross. Аліас Flexor_Incline_Dumbbell_Curls → incline-db-curl.

## 16.12 — перевірка підлоги, черга `fx3.txt` (24 відео, anim-v43)
push_up ×4 (включно з decline), incline ×3, mountain_climbers, kneeling ×4 (_kneel_tall і копії в cable_crunch / twist),
sit_up, cross_body_crunch, oblique_crunches (+ `pronfix`: нижня кисть була −155°), reverse_crunch, leg_pull_in,
lying_leg_raise, glute bridges ×3, oblique_floor_crunch, side_plank, superman. Значення — у RULES.md.

## 16.12 — партія 31, `ex_b30.py` / `b30.txt` (anim-v44, 308 відео)
spider_curl (`_prone_incline` 45°, EZ), reverse_bb_preacher_curl (обгортка preacher_curl, зворотний хват),
seated_palms_up/down_wrist_curl (`_wrist_curl`: передпліччя по стегнах, рух лише кистю), push_press (підсід 7,5 см),
floor_press, seated_good_morning (низький бокс лише під сідниці), alternating_cable_shoulder_press (цикл),
cable_chest_press (сидячи на лаві зі спинкою — так в описі; перша версія стоячи була неправильна),
cable_rope_rear_delt_row (підставка для ніг 0,68 м). 20 аліасів (ланцюги/гуми, гирьові жими, згинання зап'ясть).
Черга `fx4.txt`: reverse_barbell/cable/db curl і drag_curl — неправильна підсвітка м'язів (див. RULES.md, `tools/muscle_keys.py`).
Перед кожною новою вправою звіряй опис у `i18n/exercises.uk.json` (сидячи/стоячи, обладнання).

## 16.12 — партія 32, `ex_b31.py` / `b31.txt` (anim-v45, 318 відео)
reverse_machine_flyes (сидячи обличчям до пек-деку, грудьми на подушці; осі важелів над плечима), machine_preacher_curl
(важіль обертається навколо лінії ліктів), incline_cable_chest_press (похила 35°, нижні блоки з боків), seated_one_arm_cable_row
(`_row_station`/`_row_sit`; вільна рука на талії вище кореня стегна: `wh_z` 0.24), low_pulley_row_to_neck,
standing_overhead_bb_tri_ext і incline_bb_tri_ext (`_overhead_ext`, `_short_incline` — спинка до верху лопаток, мінімальний згин 20–22°),
cable_incline_tri_ext (розгинання вниз до стегон, блок високо за головою — трос над обличчям), pulldown_behind_neck (блок трохи
позаду голови, голова вперед), cable_palms_up_wrist_curl (`_wrist_curl(True, cab=True)`; параметр не можна називати `cable` —
він затуляє функцію `cable()`). Аліаси: Cable_Wrist_Curl, Dumbbell_Raise → db-upright-row, Double_Kettlebell_Push_Press → push-press.

## 16.12 — партія 33, `ex_b32.py` / `b32.txt` (anim-v46, 328 відео)
calf_machine_shrug (подушки на верху плечей: `upper.head` + 5 см, ззовні від шиї; вищі — в щелепі), leverage_shrug (платформа
тренажера позаду стоп), pull_through (руки звисають з плечей під кутом −21°…+9°; ближчий блок — трос між ногами нижче промежини),
wide_grip_rear_pullup (`_pull_body`: тіло перед перекладиною; вільний поворот передпліч ішов у супінацію −32 → `hinge` 1 + `tw` 14),
v_bar_pullup, lying_cg_bb_tri_ext_behind_head (лава L 1.0 зміщена: гриф падає за її край, ноги поза її ніжкою),
straight_bar_bench_mid_rows (менші млинці 0.17), standing_low_pulley_one_arm_tri_ext (права рука тримає ліве плече),
cable_reverse_crunch (манжета як D-кільце спереду щиколотки; руки за головою → шия 38°), smith_machine_hip_raise.
Аліас Low_Cable_Triceps_Extension → cable-lying-tri-ext.

## 16.12 — перегляд партії 33, черга `fx5.txt` (6 відео, anim-v47)
wide_grip_rear_pullup (вільний поворот + `supmax` 60), standing_overhead_bb_tri_ext (`hinge` 1, `sx_tw` 184),
lying_cg_bb_tri_ext_behind_head (`hinge` 1, `lb_tw` 180), straight_bar_bench_mid_rows (`bm_low` 0.545),
standing_low_pulley_one_arm_tri_ext (`hinge` 1, `lp_tw` 150, права рука на поясі), smith_machine_hip_raise (ноги IK під грифом).
`ex_an.py`: `{"kadbg":1}` друкує кут лінії кісточок до грифа (`KABAR`).

## 16.12 — партія 34, `ex_b33.py` / `b33.txt` (anim-v49, 338 відео) + черга `fx6.txt`
`_arm_pad_machine(ext)` — machine_bicep_curl / machine_triceps_extension (подушка під плечима 26° вниз, важіль навколо ліктів),
dip_machine, natural_glute_ham_raise (тіло однією лінією обертається навколо колін, валик над щиколотками z 0.205),
cable_seated_crunch, weighted_sissy_squat (стійка спереду зліва, хват «молотом»; диск за обід правою рукою — долоня на центрі
диска пропускала передпліччя крізь нього), two_arm_kb_military_press, one_arm_kb_push_press, kb_seated_press, alternating_kb_floor_press.
Жими гир над головою: долоня вгорі вперед (`kb_pin` 0.2), `hinge` 1 і м'який локаут 0.565 — вільний поворот перекидав
передпліччя (91 → −30 → 172). Тим самим перероблено alt_kb_press і kb_thruster (`fx6.txt`).

## 16.12 — перевірка хвату (`kascan.sh`, результат `kascan.txt`), черга `fx8.txt` (anim-v50)
135 вправ зі штангою/грифом, `kadbg` у p 0 / 0.5 / 1 (кут лінії кісточок до грифа, L/R). Понад 25°: жими Бредфорда (41°,
фіксований `bf_tw` 110) → розклад повороту `_bf_tw(q)` у `ex_b28.py` (ключі зі сканування tw 60…180), тепер ≤ 8°;
reverse_grip_pulldown (32° унизу) → `devmax` 50, 24°. 15–22° (шраги, хак-присід, деякі тяги) лишив — гриф трохи навскіс,
це природно для широкого/вузького хвату. Ручки, гантелі й гирі малюються вздовж KA, тож їхні кути не важать.

## 17.12 — партія 35, `ex_b34.py` / `b34.txt` (anim-v51, 348 відео)
`_side_dead(e,hz,HX,HY)` — тяга з руками з боків (трап-гриф, блоки): бісекція висоти таза, щоб звислі руки діставали ручок,
таз назад разом із нахилом. trap_bar_deadlift (шестигранна рама, підняті ручки +6 см, млинці на підлозі на старті),
cable_deadlifts (руки ±0.285 — на 0.24 кисті заходили в стегна), front_plate_raise (кулак навколо вертикального обода
вимагав передпліччя вздовж осі хвату внизу → долоні плазом на ободі, пальці вздовж), reverse_plate_curls (хват на 11 і 1,
`hinge` 1), svend_press (пальці вперед, плоскі долоні, млинці на 0.30 перед грудьми), car_drivers (цикл, ±62°),
`_lev_press` — важільні жими вгору/вниз (для «вгору» широкі осі 0.56 і довгі ланки 0.21, щоб важелі не перетинали руки),
lying_t_bar_row (`_prone_incline`, вісь важеля на бісектрисі хорди низ–верх на підлозі, ручки на стійках 0.34 під подушкою —
коротші пропускали важіль між стегнами), one_arm_high_pulley_side_bend (хват знизу = долоня до плеча, твіст ≈ −10).

## 17.12 — перегляд партії 35: `fx9.txt` (anim-v52) і `fx10.txt` (anim-v53)
fx9: svend_press (млинці за долонями, `sv_rng` 0.25), leverage_incline / leverage_decline_chest_press (`_lev_press`:
вісь на бісектрисі хорди, `Matrix.Rotation`; вниз — `ld_pvx` 0.62, `ld_lk` 0.25), lying_t_bar_row (млинці перпендикулярно
до важеля), one_arm_high_pulley_side_bend (блок `PP` над рукою на старті, `ZP` 2.30, стійка `TX` 0.80, нахил `rot(bn, b/4, 'Y')`
до блока, `sb_ang` 34, рука й долоня в системі грудей `T3`, хват знизу, камера ширша).
fx10: та сама помилка «важіль росте» знайдена в `ex_an.py` — chest_press (вісь над серединою шляху, `cp_pz` 1.30, камера
фронтальніше `cp_cx/cp_cy/cp_cz` −1.25/3.35/1.30, щоб важіль не перетинав обличчя) і shoulder_press (висота осі на бісектрисі).
lying_t_bar_row: користувач — «хіба блинці правильно стоять?» → бічні втулки `lthn` (x ±0.22…0.50) на передньому кінці B,
млинці r 0.17 на x ±0.38 (`lt_px`, `lt_hx`). Перевірка: grip ≤ 1.3 мм, перетинів немає, jerkscan ok.

## 19.12 — `fx11.txt` (anim-v54): труби важелів не прокручуються
Користувач: «Жим від грудей у тренажері — чому ручки тренажера крутяться?» Причина: `setbeam` без `up` — крен труби від
`to_track_quat`, а важіль висить майже вертикально й проходить через вертикаль, тож крен змінювався на 158° за повтор.
`setbeam(o, a, b, up=None)`: з `up` локальна x труби = `up` без складової вздовж труби. chest_press і shoulder_press — `lax[s]`
(вісь обертання важеля з `ends`), `_lev_press` — `arc[s][0] × arc[s][1]`. Перерендерено chest_press, leverage_incline і
leverage_decline (у shoulder_press крен змінювався лише на 1.5°). Аудит усіх `setbeam` у русі (`OPT rolldbg`): згинання ніг,
тренажери для біцепса/трицепса, згинання ніг сидячи — один стрибок на 180°, для квадратної труби непомітний; reverse_machine_flyes —
поворот навколо вертикалі, старий спосіб і так жорсткий.

## 20.12 — партія 36, `ex_b35.py` / `b35.txt` (anim-v55, 358 відео)
cable_incline_pushdown (сцена `cable_incline_tri_ext`, прямі руки від голови до стегон), around_the_worlds (долоні вгору, руки на
рівні плечей, 26° → 160°), side_lying_external_rotation (`_side_lie`: лежачи на правому боці, ноги складені; `_head_on_arm`: нижня рука
вздовж лави, голова на ній; аліас Dumbbell_Lying_Supination), db_lying_pronation (на животі, плече вбік, передпліччя від вертикалі до
горизонталі вперед, лоб на руці), alternating_kb_row (цикл, гиря, що відпочиває, стоїть на підлозі: таз 0.605, нахил 74°, гирі на 12 см
попереду від гомілок), shotgun_row (розкладка ніг, долоня з легкої пронації до супінації, вільна рука на поясі: на стегні вона
провалювалась у ногу), kneeling_cable_tri_ext (на колінах, тулуб горизонтально, лава 0.45 під плечима й лобом, шия −12; t0 100),
barbell_incline_prone_curl (`_prone_incline` + штанга), close_grip_db_press (поперек лави з нахилом 22°, долоні на нижній частині
гантелі як у `single_db_front_raise`, лікті 0.6 назовні, нижня точка +6 см над грудьми), one_arm_long_bar_row (лендмайн збоку на
x −0.40, млинці 0.12, рука до пояса; аліас Bent_Over_One-Arm_Long_Bar_Row). Відкладено: One-Arm_Incline_Lateral_Raise (лежачи на
боці на похилій лаві), Cable_Seated_Lateral_Raise (троси навхрест під колінами), Iron_Cross (немає інструкції).

## 20.12 — перегляд партії 36: `fx12.txt` (anim-v56)
close_grip_db_press: гантель ставиться від середини кистей + (0, −0.011, 0.0437) (виміряно `cddbg`, однаково в усіх досяжних кадрах),
`cd_top` 0.44 (досяжність 0.502 замість заблокованих 0.515). one_arm_long_bar_row: `lb_gap` 0.15 від кулака до втулки (було 0.08).

## 20.12 — партія 37, `ex_b36.py` / `b36.txt` (anim-v57, 368 відео)
chair_squat (= `smith_squat` зі стопами на 0.36 попереду й нахилом 10), deficit_deadlift (подіум 5 см, `dd_sd` 0.555),
good_morning_off_pins (старт унизу на страхувальних упорах, упори під грифом у нижній точці), front_raise_and_pullover (−78° → 84°,
кісточки до грифа 14° на стегнах — межа зап'ястка), kneeling_squat (таз на дузі навколо коліна), smith_machine_leg_press (лежачи на
маті, середина стопи під грифом, гриф лише вертикально, `pronfix` для рук на маті), wide_grip_decline_bb_pullover (`_decline_scene`,
розкладена досяжність), press_sit_up (ролики кешуються з e=0, таз +48°, руки до вертикалі), barbell_rollout_from_bench (як `ab_roller`,
коліна на лаві, `rb_a1` −10), leverage_deadlift (`_side_dead` + жорсткі важелі з осями попереду на середині висоти).
Аліаси варіантів з ланцюгами/гумами на базові відео. `fx13.txt`: deadlift перероблено (`dl_sd` 0.555 у `ex_more.py`).

## 20.12 — аудит хвату базових вправ, `fx14.txt` (anim-v58)
`tools/gaudit.sh` по 60 вправах `ex_an.py` / `ex_more.py`: > 4 мм — romanian_deadlift 71, rack_pull 22, db_shrug 21, leg_extension 16,
bent_row 16, db_lunge 9, calf_raise 9, reverse_fly 8, db_row 7, leg_press 6. Виправлено (`rdl_L` 0.55 з ковзанням по ногах, `rk_sd`
0.555, `ds_drop` 0.545, `br_drop` / `dl2_drop` / `cr_drop` / `dr_drop` 0.555, `rf2_L` 0.54, ручки `le_hz` 0.075 разом із сидінням
`le_sz` 0.185, ручки `lp2_hz` 0.045) і перерендерено; тепер усі ≤ 1 мм.

## 20.12 — аудит хвату партій 6–13, `fx15.txt` (anim-v59)
80 вправ `ex_b6`…`ex_b13`: > 6 мм — seated_leg_curl / thigh_abductor / thigh_adductor 16 (ручки `_seat56` на PZ−0.10 → `s56_hz` 0.075),
farmers_walk 20, kb_sl_deadlift 17, db_squat 17, split_squat_db 9, db_rear_lunge 9, db_side_bend 8, tbar_row 8 (`tb_drop` 0.555),
pallof_press 12 (`pp_reach` 0.31). Звисла рука: `_hang_z(sh, x, y)` у `ex_more.py` (досяжність 0.555 з урахуванням зсуву по x/y).
Попутно: подушки зведення стегон 4 см у стегнах при розведених ногах (`hm_off` 0.13 для зведення), задня стопа у випадах назад
5 см під підлогою (`rl_az` 0.14, `rl_fy` 0.75), гантелі болгарських присідань у стегні після підйому (`ss_hx` 0.27). Лишились ≤ 6 мм:
calf_press_lp, rope_sa_pulldown, close_ez_curl, db_one_arm_press.

## 20.12 — аудит хвату партій 14–20, `fx16.txt` (anim-v60)
69 вправ: > 6 мм лише kb_sumo_high_pull 31 (ручка по центру, плечі збоку: досяжність через `_hang_z`), rear_delt_bb_row 16 (широкий хват),
lying_rear_lateral 16 (`lr_L` 0.55), close_bb_curl 7 (`cb_fist` 0.056). Партії 21–36 ще не перевірені аудитом (робились із перевіркою хвату).

## 20.12 — аудит хвату партій 21–36, `fx17.txt` (anim-v61)
159 вправ: > 6 мм — low_pulley_delt_raise 69 (зсув уперед додавався поверх довжини руки → напрям нормується до 0.555), rear_delt_head_on_bench 16 (`rh_L` 0.55),
bent_low_pulley_lateral 16 (`bl_L` 0.55), pallof_press_rotation 12 (`pp_reach` 0.31), standing_cable_lift 7 (`cl_reach` 0.555). Аудит усіх вправ завершено.

## 20.12 — партія 38, `ex_b37.py` / `b37.txt` (anim-v62, 378 відео)
`_bar_down_legs`, `_rdl` (тіло румунської тяги з висотою подіуму, шириною стійки й прямішими колінами); romanian_deadlift_from_deficit
(подіум 6 см, глибина ×1.08), wide_stance_stiff_legs (стійка ±0.27, хват ±0.21 між колінами), snatch_deadlift (хват ±0.52),
jerk_dip_squat (= `front_squat` з `fs_dz` 0.12), frankenstein_squat (гриф на дельтах `fk_z` 1.395, руки вперед долонями вниз),
overhead_squat (хват ±0.50, гриф між лінією плечей і серединою стопи), one_arm_side_deadlift (власна бісекція тазу до 0.30 і нахил
корпусу до грифа, вільна рука вбік: на поясі занурювалась у стегно), snatch_shrug (вихід на носки: щиколотка +1.25·rise, уперед на
0.35·rise, стопа (0, −0.62, −0.78)), hanging_bar_good_morning (`_chain`: два відрізки, провисання за довжиною), bent_over_two_arm_long_bar_row
(обидві кисті на грифі одна перед одною, кожна зі свого боку). Аліас Clean_Deadlift → deadlift.

## 20.12 — партія 39, `ex_b38.py` / `b38.txt` (anim-v63, 388 відео)
`_torus`, `_trx_handle`/`_trx_set` (ручка, два короткі ремінці до вершини, ремінь до анкера). mixed_grip_chin (L прямий як pull_up, R
зворотний як chin_up), gironda_sternum_chins (нахил −8→−32°, плечі на 11 см за перекладиною, голова назад), ring_dips (pose від dips,
кільця нахилені `rd_tilt` 35), inverted_row_with_straps (inverted_row з ручками на ременях від рами), suspended_row (анкер 1.30 м попереду,
2.35 м угорі; п'ята 7.8 см, бо при 6.8 стопи на 15 мм у підлозі), suspended_push_up (ручки на 0.32 м, хват ±0.30, анкер на 1.10 м попереду
і ±0.25 ширше, глибина HZ+0.18: на +0.13 плечі деформувались), weighted_bench_dip (обгортка bench_dips: `bd_az` у `ex_b10.py` — висота п'ят,
типово 0.075, тож старе відео не змінилось; друга лава під п'ятами `wb_by` −0.17, блин r 0.14 ближче до колін, бо інакше в стегнах/животі),
standing_leg_curl (права нога, опорна ліва на сходинці 15 см, бо висяча стопа йшла в основу; ролик на важелі з віссю в коліні),
reverse_hyperextension (ничком, таз за краєм подушки, маятник з віссю на рівні кульшових суглобів, валики спереду й ззаду щиколоток),
wrist_roller (руки паралельно, `_pin_arm` + обидві кисті разом ±30°, мотузка коротшає на 0.70 м; руки вперед під кутом дали KABAR 14°).

## 20.12 — fx18: 9 виправлень після перегляду (anim-v64)
chair_squat (`sm_z0` 0.76, `sm_y0` −0.10: таз ближче до стоп; у `ex_b6.py` додано `sm_y0`, типово 0.02), good_morning_off_pins і
hanging_bar_good_morning (рама за шляхом грифа, камера (1.6, Y0−2.9) поза рамою, `_chain_links`), front_raise_and_pullover (`fr_via` 1,
twist 172 на всіх кадрах, KABAR ≤10), smith_machine_leg_press (`sl_kx` 0.04, стопи ±0.13, прокрутка стегна ~5° замість 30),
rear_delt_head_on_bench (`rh_ang` 30, лава з хребтом, двома стійками й основою), pallof_press і pallof_press_rotation (`pp_py`/`pr_py` 0.44,
ланка 5 см під ручкою; стек тепер `max(0, pre + ΔL)` без злому на ΔL = 0, бо jerkscan давав ×2.3), weighted_bench_dip (`bd_ae` 1, лава й
п'яти зафіксовані, блин `wb_t` 0.14 / `wb_pz` 0.15). Інструмент: `ftdbg` в `ex_an.py`.

## 20.12 — fx19: два повторні виправлення (anim-v65)
hanging_bar_good_morning: стійки на x ±1.16 (`hg_px`) за кінцями штанги; weighted_bench_dip: блин кладеться на шкіру (`wb_hmax` 0.13).
Партія 40 (`ex_b39.py`, `b39.txt`) у роботі: scapular_pull_up, board_press, pin_presses (`_bench_var`), clean_shrug, clean_pull, weighted_crunches,
4 вправи з еспандером (`_band`: гантелі прибираються, ручки йдуть за кулаками, стрічка під стопами від зовнішнього краю).

## 20.12 — партія 40 (anim-v66, 398 відео)
scapular_pull_up (плечові суглоби на 0.562 під грифом, ключиці 24→−4°, тулуб піднімається), board_press (2 дошки 0.038, `_bench_var`),
pin_presses (рама: стійки x ±0.62, штифти під грифом на +9 см), clean_shrug (обгортка snatch_shrug: хват 0.25, без виходу на носки, литки
не активні), clean_pull (`cp_f`/`cp_x0`: тяга з підлоги перекривається з розгинанням на носки та шрагом), weighted_crunches (блин r 0.14,
кулаки на ободі), upright/lateral/shoulder_press_with_bands (`_band`), calf_raises_with_bands (ручки біля плечей, подушечки на стрічці,
`cb_bu` 6 мм, бо на носках пальці йшли в підлогу на 14 мм).

## 20.12 — партія 41 (anim-v67, 408 відео)
`_fly_arc(mode)`: apart (стрічка між кулаками, φ 6→70°, бо далі стрічка йшла в груди), back (рама попереду 1.20 м, ручки вертикально),
cross (рама позаду 0.95 м, кріплення на 0.35 нижче плечей). close_grip_ez_curl_with_band (обгортка close_ez_curl, гума від 0.80 півдовжини
грифа), squats_with_bands, weighted_squat (лави x ±0.30, руки в сторони, бо звислі йшли в стегна; ланцюг 0.50), knee_hip_raise_on_parallel_bars
(`_pin_arm` з передпліччям уперед, подушки за ліктями з першого кадру), hanging_pike (через `via` передпліччя крутилось −14→168, без `via`
17→145 плавно, як у pull_up), bb_behind_back_wrist_curl (`bw2_sg` −1: з +1 гриф ішов у сідниці), donkey_calf_raises (таз 82°, валик на
найвищій шкірі над кульшовими суглобами, ручки на 0.34 нижче плечей, щоб угорі діставали).

## 21.12 — fx20, fx21 (anim-v68) і партія 42 в роботі (`ex_b41.py`, `b41.txt`)
fx20: clean_shrug (`ss2_up` 0.044, нахил стопи пропорційний підйому). fx21: band_pull_apart і back_flyes_with_bands (камера ззаду),
weighted_squat (`ws_z0` 0.785), knee_hip_raise_on_parallel_bars (`kh_tilt` 0), hanging_pike (`hp_via` уздовж корпусу і `pronfix`),
seated_band_hamstring_curl і external_rotation_with_band (партія 42 ще не в застосунку). Band_Lateral_Raise_Standing — це та сама вправа,
що lateral_raise_with_bands: буде аліасом. У застосунку назва Band_Hip_Adductions «Привідні рухи», хоча в описі відведення.

## 21.12 — партія 42 (anim-v69, 418 відео)
`_bpost` (стовп із базою, `thin` — круглий для кулака), `_cuff`/`_cuff_set` (манжета на щиколотці, гума від її зовнішнього боку до анкера).
band_cross_body_lateral_raise (`slerp` напрямку руки, гума від подушечки лівої стопи), `_rot_band` (зовнішня й внутрішня ротації через `_rotation`
з фіксованим twist 96), `_leg_band(ext|flex|abd)` (для ext нахил стопи 0.45 від нахилу ноги, бо пальці йшли в підлогу на 32 мм; для abd
стовп на (0.55, −0.25), щоб рука діставала, а гума проходила перед опорною щиколоткою), seated_band_hamstring_curl, hip_lift_with_band
(обгортка glute_bridge, гума через найвищу шкіру над тазом), band_skull_crusher (обгортка skull_crusher без грифа), band_single_leg_glute_bridge
(ліва рука ближче до голови, бо гума йшла крізь ліве стегно). integ.py: назва з i18n необов'язкова (для частини вправ її нема).

## 21.12 — партія 43 (anim-v70, 428 відео)
`_kb_floor(std|legover|ext)` (лежачи, плече на підлозі, вільна рука вбік на підлозі; щиколотки на 0.078, бо стопи йшли в килимок на 8 мм),
`_kb_one_press(side|para)` (side — з `_kb_rack`, нахил корпусу 5° від гирі; para — лікоть убік, долоня вперед), one_arm_overhead_kb_squat
(рука вертикально над серединою стоп, вільна рука вбік), kettlebell_pistol_squat (гиря за ріжки, вільна нога вперед 28→84°),
kettlebell_windmill (таз убік і вниз, бокове згинання 56°, ліва рука ковзає по передній поверхні стегна з відступом 0.15, бо входила в стегно
на 47 мм), kettlebell_pirate_ships (cycle2; поворот 44°, бічний кут 22°, ручка на 0.49 від плечей — з 0.56 дальня рука не діставала на 8 см),
plate_twist (блин r 0.14 за боки, кулаки на ободі).

## 21.12 — партія 44 (anim-v71, 438 відео)
`_back_hand` (вільна кисть на попереку; точки задаються в координатах спокою, а тіло в спокої стоїть на y = Y0, тож поперек — y ≈ 0.02,
кисть на 0.06; з 0.19 рука висіла в повітрі над спиною у віджиманні). `_windmill(adv|double)`: друга гиря на початку висить перед лівим
стегном, унизу — всередині від ноги (з самого початку всередині рука йшла в пах). `_pu_body(TY,spread)` і `_palm` для віджимань:
single_arm_push_up (ноги ширше, права долоня під плечем), pushups_close_and_wide (cycle2; між повтореннями долоні переставляються по черзі
з підйомом 3.5 см), isometric_wipers (cycle2; тіло повертається навколо носків і нахиляється до навантаженої руки, після нахилу тіло
піднімається, бо нижня стопа йшла в підлогу на 20 мм). crunch_legs_on_ball (фітбол r ≈ 0.26 під п'ятами; кисті біля скронь на cb_hy −0.07,
бо з 0.03 вони були на 10 см під підлогою). janda_sit_up (обгортка sit_up, руки схрещені на грудях, щиколотки на 0.078). wrist_rotations_
straight_bar (cycle2; кисті в протифазі, плече трохи змінює кут, щоб гриф лишався рівним, інакше він гойдався, як гойдалка).
gorilla_chin_crunch (стегна з вертикалі до грудей, гомілки з горизонталі назад до вертикалі). one_arm_floor_press (нейтральний хват, гриф
уздовж тіла; короткий гриф half 0.52 і блини r 0.12, бо довгий упирався в праве стегно; низ ближче до голови).

## 21.12 — партія 45 (anim-v72, 448 відео) і fx22
`_rest(bone)` (кінці кісток у координатах спокою для `tf(...)@`). cocoons (таз котиться навколо spine2, після пози тіло опускається на
найнижчу точку шкіри, бо зігнута спина висіла на 4 см; у кінці стегна майже вертикально, руки зовні колін — раніше руки йшли крізь гомілки,
стегна в тулуб). body_up (долоні на місці; `_palm(..., pd=(0,0.6,-0.8))`, бо з (0,1,0) передпліччя крутилось 7 → 172; верх 0.47, бо з 0.50
рука не діставала і долоні їхали на 2.6 см). alternating_renegade_row (cycle2; полюс ліктя плавно переходить від опорного до тягового,
бо перемикання при k=0 перекидало лікоть між кадрами, ривок ×14). `_neck_iso(fb|sd)` (руки між утриманнями з явним поворотом
передпліччя; збоку — лікоть попереду на рівні плеча, долоня на скроні; підйом руки — змішування напрямків плеча й передпліччя між
крайніми позами, передпліччя йде через перед (квадратичний slerp), бо звичайний slerp вів кисть крізь груди, а лінійний шлях кисті
давав рваний рух ліктя). `_jump(tuck|star|rocket)` (за jump_squat: криві присіду, польоту, носків, розведення і рук).
barbell_ab_rollout (вкладене бісекціювання: нахил ніг при заданому нахилі тулуба, щоб плечі були над грифом; потім нахил тулуба, щоб
гриф дійшов до y). hyperextensions_no_bench (валик на литках зі стрічками до рами лави замість партнера).
fx22: band_skull_crusher (`sk_fixpole`, `sk_thmin` 9 — лікоть перескакував на 2 см біля локауту), band_single_leg_glute_bridge (нога
пряма вгору, нормаль підошви вздовж гомілки — стрічка міняла бік і йшла крізь ногу), janda_sit_up (фіксований twist 2°).
Інструменти: `jdbg` (лікоть, зап'ястя, коліно, щиколотка по кадрах — шукати стрибки швидкості), `hddbg` (кисть: чи не ковзає).

fx23 (anim-v74): seated_band_hamstring_curl — pdir (-sgn,0,-0.3) для кулаків на краях лави (twist був −81, за межею супінації); знайдено повторною
перевіркою twcheck з правильним TW_PS (через пробіли) для партій 39–45; усі інші вправи без стрибків повороту й ривків суглобів (jdbg).

## 21.12 — партія 46 (anim-v75, 458 відео)
plyo_push_up (cycle2; висота плечей за кривою, угорі долоні відриваються на 0.85 від підйому плечей). `_lunge_jump(split|scissors)`
(випад: передня щиколотка 0.075, задня на подушечці 0.168 — з 0.10 пальці йшли в підлогу на 5–7 см; у польоті ноги разом або
міняються з підігнутими колінами). `_hop(kick2|kick1)` (п'яти до сідниць; kick1 — права нога зігнута попереду весь час).
push_up_to_side_plank (cycle2; поворот навколо лінії опорне плече → опорна стопа, а не долоня → стопа — тоді плече падало вбік
і рука згиналась; вільна рука з поступовим twist 157 → 100; нижня стопа на ребрі +3.4 см). Фітбол `_fitball(R 0.275)`:
exercise_ball_crunch (`_cross_arms` з twist 2°), push_ups_feet_on_ball (носки на верху м'яча, `toe_z` = 2R+0.035, нахил тіла
70–125°), exercise_ball_pull_in (плечі над долонями, кут тулуба −4 → −34°, щиколотки на 0.985 довжини ноги — з 0.80 м ціль була
поза досяжністю і коліно перескакувало; м'яч під гомілками бісекцією відстані до гомілки), ball_leg_curl (шия згинається на кут
підйому тулуба, інакше голова йшла в підлогу на 8 см). vertical_swing написано, але не включено: кисті з гантеллю йдуть у пах.

## 21.12 — партія 47 (anim-v76, 468 відео)
physioball_hip_bridge (плечі на м'ячі на 2R+0.13, м'яч трохи ближче до голови — інакше спина входила на 6 см при опущеному тазі),
weighted_ball_hyperextension (таз на 2R+0.15, м'яч під животом зі зсувом 0.11 до голови; щиколотки на 0.178 і на 0.55 позаду
таза — з 0.80 ноги не діставали підлоги на 13 см; кут −16 → 12°), floor_glute_ham_raise (лінія коліно–плече нахиляється на 62°,
долоні на підлогу в останній третині; валик на ахіллах, стійки зовні мату), `_plate_neck` (лежачи на лаві, голова за краєм;
млинець тримають обидві руки за обід), side_to_side_chins (cycle2; таз убік 0.13 і нахил 9° до робочої руки, корпус відхилений
назад 22°), band_good_morning (стрічка від подушечок стоп угору перед тілом до кулаків, через верх плечей на шию — пряма від стоп
до плечей ішла крізь тулуб), suspended_reverse_crunch / suspended_fallout / suspended_split_squat (`_trx_handle`).

## 22.12 — партія 48 (anim-v77, 478 відео)
crucifix (руки до горизонталі до p 0.55, далі утримання), isometric_chest_squeezes (долоні разом перед грудьми, x 0.045 / y 0.36 /
z 1.26), overhead_slam (cycle2; ключові пози присід → замах → носки, м'яч `_hold_ball` з twist 90°; кисті плавно відпускають м'яч
за 0.09 після кидка — інакше кисть стрибала в момент відриву), supine_chest_throw (cycle2; витягування рук до 0.66, м'яч до 0.95 м),
kneeling_arm_drill (cycle2), handstand_push_ups (стіна на Y0−0.45, тіло перевернуте, п'яти на 0.10 від стіни — інакше входили в
стіну; `_flat_palm` пальцями від стіни), platform_hamstring_slides, seated_head_harness_neck (кільце шлейки r 0.146 — менше йшло
крізь голову; ремені кільце → щелепа → гак, ланцюг і млинець), speed_band_overhead_triceps (`_pin_arm` без `bar` — з bar кисть не
діставала петлі на 0.34; кут ліктя 135 → 24), band_prone_pull_apart (twist руки 150°).

## 22.12 — партія 49 (anim-v78, 488 відео)
weighted_jump_squat (jump_squat зі штангою на плечах, частковий присід), decline_cg_bench_skull (cycle2: перша половина — жим вузьким
хватом до низу грудей, друга — французький жим; обидві через `_pin_arm` з однаковою верхньою позою, лікоть жиму з `_ik_elbow`),
band_good_morning_pull_through (гума від низької стійки попереду через кулаки й верх плечей на шию; кулаки x 0.16 / y 0.28 — з 0.13 /
0.25 кисть перескакувала на половині нахилу), smith_machine_pistol_squat (`_bis` по y таза, щоб гриф ішов по рейках; стопа на 0.26
попереду), otis_up (sit_up + млинець за обід, жим над головою, не лягати повністю), cable_seated_lateral_raise (схрещені троси через точку
під коліном), decline_reverse_crunch (`_hu_bench`: лава головою вгору з ручкою за головою; ручка на 0.95 / −0.10 — нижче рука
не діставала), weighted_situps_bands (гума через верх плечей), landmine_180s (поворот таза навколо світової Z, хребта — навколо осі кістки;
tw 90), battling_ropes (хвилі `sin(2π(3t − s/1.25))` по 34 сегментах, вісь кулака перпендикулярна до руки).

## 22.12 — партія 50 (anim-v80, 498 відео) і виправлення 24–25 (anim-v79)
Взяття гир — `_kb_clean` (рука йде по кривій Безьє, гиря перевертається над кулаком), поштовх — один повтор на 96 кадрів, джаммери — `_jammer`
(стопи стоять, хват один), glute_ham_raise (коліна за подушкою, тіло пряме), one_arm_chin_up (`_towel`), single_leg_high_box_squat
(вільна п'ята до підлоги поруч із боксом). Виправлення 24–25 — 21 + 7 вправ після перегляду, правила — в RULES.md.

## 23.12 — партія 51 (anim-v81, 508 відео)
side_jackknife (`_on_side`, `_hand_head`), ab_crunch_machine (два важелі: груди та ноги), weighted_ball_side_bend, lying_machine_squat (каретка
на рейках), jefferson_squats (гриф між ногами, хват 0.19 / 0.22), one_arm_incline_lateral_raise, cable_russian_twists (плечі піднімаються на 5 см
під час повороту, інакше м'яч входить у лопатку), iron_cross, chain_handle_extension (ланки лягають спіраллю на підлогу), bodyweight_flyes
(грифи котяться без ковзання).

## 23.12 — партія 52 (anim-v82, 518 відео)
band_prone_lat_pulldown / band_prone_one_arm_lat_pulldown (гума йде над головою: кисті спершу вгору на 0.20–0.22, тоді назад; tw 165),
band_chest_fly_bent_over (зап'ястки перехрещуються, ліва вище на 5 см), chain_press (`_chain_set`; кисті ширше плечей, інакше ланцюг іде
крізь плече), rickshaw_deadlift (рама цілком, `_side_dead`), anti_gravity_press, squat_with_plate_movers, downward_facing_balance,
bodyweight_mid_row, cat_stretch. Вправи із саньми не роблю: на зворотному ході трос мав би штовхати сані.

## 23.12 — партія 53 (anim-v83, 528 відео): розтяжки
childs_pose, pelvic_tilt_into_bridge, kneeling_hip_flexor, standing_toe_touches, standing_lateral_stretch, seated_floor_hamstring_stretch,
hamstring_90_90, front/side_leg_raises (`_leg_swing`, `_chair`), rear_leg_raises. Червоним показано м'яз, що розтягується.
Помічники: `_kneel_shin`, `_palms_mat`, `_hand_head`; `_flat_palm` отримав параметр `via`.

## 24.12 — партія 54 (anim-v84, 538 відео): розтяжки
hug_knees_to_chest, one_knee_to_chest, ankle_on_the_knee (`_thigh_hands`; ліва рука йде між ногами), triceps_stretch (`via` вперед, без hinge),
shoulder_stretch, side_neck_stretch, calf_stretch_hands_against_wall (стіна на 0.59), middle_back_stretch, overhead_stretch, lower_back_curl.

## 24.12 — партія 55 (anim-v85, 548 відео)
upward_stretch, shoulder_raise, elbows_back, dynamic_chest_stretch, standing_hip_flexors, scissor_kick і hip_circles_prone (cycle2),
hamstring_stretch (ремінь — `_tube` навколо подушечки стопи), runners_stretch, sit_squats.

## 23.12 — партія 56 (anim-v86, 558 відео)
arm_circles, shoulder_circles, standing_hip_circles (cycle2), torso_rotation (`_ball_hands` з фітболом r 0.235), toe_touchers, dynamic_back_stretch,
standing_soleus_and_achilles_stretch, upper_back_stretch, the_straddle, standing_pelvic_tilt. Перероблено hamstring_90_90 (стопа).

## 24.12 — партія 57 (anim-v87, 568 відео)
elbow_circles, knee_circles, windmills (cycle2), chin_to_chest_stretch, groin_and_back_stretch (`_clasp_head`), knee_across_the_body, seated_calf_stretch,
tricep_side_stretch, one_arm_against_wall, standing_biceps_stretch.

## 24.12 — партія 58 (anim-v88, 578 відео)
wrist_circles, ankle_circles, iron_crosses_stretch (cycle2), standing_gastrocnemius_calf_stretch, dancers_stretch, olympic_squat, chair_lower_back_stretch,
chair_leg_extended_stretch (`_seat_chair`), kneeling_forearm_stretch, intermediate_groin_stretch (`_tube` навколо стопи).

## 24.12 — партія 59 (anim-v89, 588 відео)
leg_up_hamstring_stretch, it_band_and_glute_stretch, seated/standing_hamstring_and_calf_stretch, peroneals_stretch, posterior_tibialis_stretch (`_band_ankle`),
snatch_pull, crossover_reverse_lunge, seated_overhead_stretch, chest_and_front_of_shoulder_stretch (палиця).

## 24.12 — партія 60 (anim-v90, 598 відео)
push_press_behind_the_neck, double_kettlebell_jerk і power_jerk (cycle1, 96 кадрів, `_keys`), bent_press, spider_crawl (cycle2), looking_at_ceiling,
chair_upper_body_stretch, on_your_side_quad_stretch, standing_elevated_quad_stretch, side_wrist_pull.

## 26.12 — виправлення литки і двох оглядів
Черги `barm.txt` (21 вправа, прямі руки) і `brev.txt` (28 вправ, огляди 24.12 + leg_up_hamstring_stretch). Причини й рішення у RULES.md, розділ «Огляди 24.12».

## 27–28.12 — партії 62–64
62 (anim-v97, 618 відео), `ex_b61.py` / `b61.txt`: snatch, snatch_from_blocks, hang_snatch, hang_snatch_below_knees, power_snatch, power_snatch_from_blocks, snatch_balance, split_jerk, squat_jerk, jerk_balance.
63, `ex_b62.py` / `b62.txt`: `_clean(e0,q1,blocks,after,db,split,smith)` — clean, clean_from_blocks, hang_clean, hang_clean_below_knees, power_clean, power_clean_from_blocks, clean_and_jerk, clean_and_press, dumbbell_clean, rack_delivery.
64, `ex_b63.py` / `b63.txt`: split_clean, split_snatch, smith_hang_power_clean, `_kb_snatch` (одна, дві гирі, розніжка), `_kb_cj` (взяття й поштовх, поштовх у розніжку), bottoms_up_clean, vertical_swing.
65, `ex_b64.py` / `b64.txt`: walking / jogging / running_treadmill, bicycling_stationary, recumbent_bike, elliptical_trainer, rowing_stationary, stairmaster, step_mill, rope_jumping. Рендериться раніше за 63 і 64.
Огляд 28.12: `brv3.txt` (anim-v98).
66 (anim-v101, 638 відео), `ex_b65.py` / `b65.txt`: bodyweight_walking_lunge, monster_walk, trail_running_walking, bicycling, inchworm, wind_sprints, frog_hops, yoke_walk, rickshaw_carry, fast_skipping.
63 інтегровано (anim-v102, 648 відео).
67, `ex_b66.py` / `b66.txt`: сани — sled_push, prowler_sprint, sled_drag_harness, sled_overhead_backward_walk, backward_drag, forward_drag_with_press, sled_row, sled_reverse_flye, sled_overhead_triceps_extension, bear_crawl_sled_drags. Помічники: `_sled`, `_drive`, `_belt` (пояс за контуром тіла), `_put_handles`.
67 інтегровано (anim-v103, 658 відео).
68, `ex_b67.py` / `b67.txt`: стрибки — hurdle_hops, front_cone_hops, lateral_cone_hops, lateral_bound, alternate_leg_diagonal_bound, single_leg_lateral_hop, standing_long_jump, side_standing_long_jump, bench_jump, lateral_box_jump. `_two_foot(S,H,tuck,lateral,long,props)` покриває всі стрибки на двох ногах; `_track_x` — смуга для руху вбік.
68 інтегровано (anim-v104, 668 відео).
69, `ex_b68.py` / `b68.txt`: вправи з боксами на рушії подій `_plyo` (кроки кожної стопи списком подій, тіло за ключами, монотонна інтерполяція `_wrapk`): bench_sprint, side_to_side_box_shuffle, single_leg_hop_progression, single_leg_push_off, single_leg_stride_jump, box_jump_multiple_response, box_skip, stride_jump_crossover, linear_depth_jump, quick_leap.
69 інтегровано (anim-v105, 678 відео).
70, `ex_b69.py` / `b69.txt`: рушій `_drill` (як `_plyo`, але ще рух убік `Sx`, змінна швидкість доріжки `wk`, поворот таза, обхід стопою іншої стопи, руки з предметом) — side_hop_sprint, depth_jump_leap, dumbbell_seated_box_jump, carioca_quick_step; окремо moving_claw_series (`_run_legs`), skating (`_skates` — ковзани на кістці стопи), wall_acceleration_drill, balance_board, conans_wheel, kneeling_jump_squat.
Виправлення `brv4.txt`: предмети на доріжці (`_pput`) — box_skip, linear_depth_jump, quick_leap, hurdle_hops, front_cone_hops, lateral_cone_hops, bench_jump.
71, `ex_b70.py` / `b70.txt`: самомасаж на ролі. `_smr(key, body, roll, free, A)` — висота тіла розвʼязується за справжньою шкірою (`_skin_co`), щоб вона входила в ролик на 9 мм; числа кешуються у `smr_cal.json` (після зміни пози видали свій ключ). Ролик проходить половину шляху тіла. Опори: `_prone_prop` (лікті), `_sit_prop` (долоні позаду), `_side_prop` (лікоть, лежачи на боці).
64 інтегровано (anim-v107, 688 відео).
72, `ex_b71.py` / `b71.txt`: розтяжки без партнера — all_fours_quad_stretch, groiners, hug_a_ball, pyramid, spinal_stretch, on_your_back_quad_stretch, stomach_vacuum, worlds_greatest_stretch, quad_stretch_belt, hip_flexor_quad_belt. Помічники: `_fold_leg` (коліно зігнуте на k°), `_hold_foot` (кисть на підйомі стопи), `_belt_foot` (ремінь навколо стопи), `_vacuum_group` (модифікатор зміщення живота).
70 інтегровано (anim-v108, 698 відео).
73, `ex_b72.py` / `b72.txt`: smr_foot, smr_anterior_tibialis, smr_neck (ручний ролик `_massage_stick`, контакт `_lift_off`), smr_brachialis, kettlebell_figure_8, kettlebell_pass_between_legs (`_kb_pass`: ліва кисть за ключами, права — дзеркало через півциклу), lunge_pass_through, finger_curls і plate_hand_squeeze (`_finger_hold`: гриф котиться по пальцях), plate_pinch (великий палець навпроти).
74, `ex_b73.py` / `b73.txt`: кидки медболу. `_ball_throw(body, AN, RD, TC, TR, fly)` — мʼяч у руках стоїть під кутом AN на відстані RD від плечей, між TR і TC летить за `fly` (`_bounce` — до стіни й назад); `_one_arm_throw` — одна рука; тіло: `_stand_body` (присід, нахил, прогин, крок), `_sit_body` (з лежачи в сід). kneeling_chest_push використовується для двох вправ (один і серія поштовхів).
75, `ex_b74.py` / `b74.txt`: силові вправи стронгменів. `_load(obj, r, HP, …)` — від підлоги на стегна, на груди і на платформу (HP=0: просто якомога вище), два кроки до платформи; `_side_hands` тримає вантаж відкритими долонями. Окремо log_lift, circus_bell, sledgehammer_swings, lunge_sprint, cable_judo_flip, power_stairs. Відео йде вперед і назад (`ps64p.txt`, pull).

## 29.12 — виправлення за відгуком (anim-v110, anim-v111)
71 партію інтегровано (708 відео). Перероблено 15 відео: 8 вправ із саньми (`_hitch`, полюс ліктя в `sled_overhead_triceps_extension`), side_to_side_box_shuffle, linear_depth_jump, one_arm_kettlebell_split_snatch (окрема поза замість `_kb_snatch(split=True)`), vertical_swing, kneeling_jump_squat, smr_latissimus, smr_lower_back. `prod.py` копіює дзеркальні кадри для вправ зі списку `sym_ok/` (рух туди й назад тим самим шляхом): удвічі менше рендеру.
- Партія 72 інтегрована (anim-v112, 718 відео), партія 73 інтегрована (anim-v113, 728 відео). Перед рендером порівнюй превʼю з референсними фото (аркуш 2 × 10 фото на партію). `smr_brachialis`: ролик зсунуто під середину плеча (x −0.06), при −0.21 рука торкалася лише його кінця.
- Партія 74 інтегрована (anim-v114, 738 відео): кидки медбола.
- Партія 75 інтегрована (anim-v115, 748 відео). `atlas_stone_trainer`: у верхній точці труба нахилена на 20° і притиснута до грудей; `sledgehammer_swings`: камеру піднято, молот не виходить за кадр.
- Партія 76, `ex_b75.py` / `b75.txt`: clock_push_up, drop_push, incline_push_up_depth_jump, plyo_kettlebell_pushups, muscle_up, kipping_muscle_up, rope_climb, london_bridges, heavy_bag_thrust, single_cone_sprint_drill. Помічники: `_pu_pose` / `_pu_palm` (віджимання з поворотом тіла й долонею на поверхні будь-якої висоти), `_rings` + `_ring_up` (кільця, що повертаються за хватом), `_cr1` (монотонні ключі без зупинок), `_rope3` (канат із трьох пасм), біг навколо конуса через `rig.matrix_world`.
- Партія 77, `ex_b76.py` / `b76.txt`: turkish_get_up_lunge / _squat (`_get_up`, усе за ключами 0…1, ps96p), open_palm_kettlebell_clean / one_arm (`_open_palm`, повний оберт гирі в польоті), tire_flip (`_tyre`, котиться через два ребра протектора), chest_push_3_point / chest_push_run_release (`_run_push`, мʼяч летить, котиться, атлет його наздоганяє), linear_3_part_start, bosu_cable_crunch_side_bends. `_plyo` отримав `wk` (рух камери), `hands`, `extra`; `_hkeys` веде вільні руки за ключами від плеча або від землі.
- Партія 76 інтегрована (anim-v116, 758 відео).
- Партія 77 інтегрована (anim-v117, 767 відео).
- Партія 78, `ex_b77.py` / `b77.txt`: перші вправи з партнером (друга фігура, `PART`, `_As`): розтяжки сидячи для задньої поверхні стегна, сідниць, біцепса, переднього пучка дельти, грудних, найширшого і трицепса, а також розгинання рук з рушником.
- Партія 79, `ex_b78.py` / `b78.txt`: партнерські розтяжки лежачи, згинання ніг з опором партнера, повні скручування з медболом спина до спини. Це останні вправи бази без анімації.

## 30.12 — огляд 30 зауважень
Нові розвʼязувачі рук і ніг: `ex_b79.py` (`ARMTRACK`, `LEGTRACK`, `_pocket`, `_dish_plate`), перевірка `tools/ca.sh` + `tools/capaudit.py`. Дві черги рендера:
- `fxa`: kettlebell_figure_8, kettlebell_pass_between_legs, lunge_pass_through, worlds_greatest_stretch, all_fours_quad_stretch, one_arm_ball_slam, supine_one_arm_throw, scoop_throw, backward_ball_throw, smr_brachialis, smr_neck, plate_hand_squeeze, finger_curls.
- `fxb`: atlas_stone_trainer, cable_judo_flip, keg_load, sandbag_load, log_lift, circus_bell, muscle_up, kipping_muscle_up, drop_push, incline_push_up_depth_jump, london_bridges, heavy_bag_thrust, turkish_get_up_lunge, turkish_get_up_squat, tire_flip, linear_3_part_start, open_palm_kettlebell_clean, one_arm_open_palm_kettlebell_clean.
Після них — партії 78 і 79 (партнерські розтяжки), це останні вправи без анімації.
- `fxc` (ривки, знайдені аудитом усієї бази): triceps_stretch, isometric_neck_sides, sledgehammer_swings, on_your_back_quad_stretch, dumbbell_clean, medicine_ball_chest_pass, kneeling_chest_push, 7 ривків штанги, power_stairs, clean_and_press, clean_and_jerk, ankle_on_the_knee, spider_crawl, one_arm_kettlebell_jerk, plyo_kettlebell_pushups, smith_hang_power_clean, push_up_to_side_plank. Рендериться після партій 78 і 79.

## 31.12 — огляд 10 зауважень
- Черга `fxe` (виправлення за відгуком): kipping_muscle_up, worlds_greatest_stretch, supine_one_arm_throw, smr_brachialis, plate_hand_squeeze, drop_push, turkish_get_up_lunge, tire_flip, open_palm_kettlebell_clean, one_arm_open_palm_kettlebell_clean (усі в застосунку, anim-v123), далі turkish_get_up_squat.
- Черга `fxf` (перекид скінінгу, знайдений скануванням): sled_overhead_triceps_extension, rocket_jump, upward_stretch, groin_and_back_stretch, frog_hops, standing_overhead_bb_tri_ext, standing_low_pulley_one_arm_tri_ext, standing_db_tri_ext, speed_band_overhead_triceps, seated_triceps_press, one_arm_db_tri_ext.
- Після партій 78–79 і `fxc`: перерендерити останні 18% кадрів у вправах `cycle`, зроблених до 31.12.
- Партія 78 інтегрована (anim-v124, 775 відео); tire_flip і turkish_get_up_squat замінено (anim-v125). Далі партія 79, `fxf`, `fxc`, потім стики циклів.
- Партія 79 інтегрована (anim-v126, 783 відео): анімацію мають усі 880 вправ бази. `lying_hamstring_partner`: партнер далі від ноги (x 0.33, y −0.64), бо стопа заходила в його плече. Перевірка `check` бачить і другу фігуру.
- Черга `fxh` (камера ширша): rocket_jump, star_jump, knee_tuck_jump, scissors_jump, split_jump. Порядок черг: fxf → fxh → fxc → стики циклів.
- `fxf` готова (anim-v128). Черга `fxi` (однобічне підсвічування): one_arm_db_tri_ext, standing_low_pulley_one_arm_tri_ext, one_arm_db_bench, one_arm_db_preacher, one_arm_flat_fly, 4 вправи one_arm_kettlebell_*. Порядок: fxh → fxi → fxc → стики циклів.
- `fxh` (anim-v129) і `fxi` (anim-v130) готові. Далі `fxc`, потім стики циклів.
- `fxc`: перші 6 у застосунку (anim-v131). `push_up_to_side_plank`: ширша камера, рука у верхній точці виходила за кадр.
- `fxc`: 16 з 23 у застосунку (anim-v133). Стики циклів: `tools/seamlist.py` (166 вправ, 1903 кадри) → `tools/seam.py` (перерендерює p ≥ 0.82, порівнює попередній кадр зі старим; результат у `seam_done/`: OK / FULL / ERROR).
- `fxc` завершено (anim-v135). Стики: 21 зі 166 у застосунку (anim-v136), публікація `tools/seampub.sh VER N`. Повний рендер потрібен: db_side_bend (рука тепер прямовисна), jump_squat (кисть правої руки висить біля обличчя).
- Стики: 66 зі 166 у застосунку (anim-v138). `seam.py` порівнює кадри поверх сірого тла (без нього контур фігури давав хибні збіги FULL) і не запускається двічі одночасно. `jump_squat`: долоні лежать на плечах, ширша камера; чекає повного рендера разом із db_side_bend (черга `fxj`).

## 02.01 — стан
- Усі 880 вправ бази, з якою починали, мають анімацію (783 відео, anim-v143). 24.12 у `main` додано ще 85 вправ без фото й анімації: вони далі, партії 80+. Частину можна привʼязати до наявних відео псевдонімами. Черги `fxa`–`fxk` порожні, стики всіх 206 циклів перевірено `tools/loopchk.py` (останній → перший кадр не більший за сусідні кроки).
- Невиконаних виправлень немає.
