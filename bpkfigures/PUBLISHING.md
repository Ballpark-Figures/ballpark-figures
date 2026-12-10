# Finishing & publishing a video

The post-`manim` pipeline: once a video's scenes are rendered and its numbers
are locked, this is how the finished video gets assembled, exported, and put on
YouTube. Cross-video (applies to every video in `Ballpark-Figures/`).

> Parts of the **Assemble** step below are reconstructed from the Battleship
> folder + working notes, not a written record — sanity-check them against what
> you actually do and correct anything that's off.

## 1. Project setup — match the renders (DO THIS FIRST)

**Set the DaVinci project's resolution + frame rate to match the manim renders
BEFORE you import a single clip.** DaVinci **locks the timeline frame rate once any
media is in the project** (the setting greys out), so getting it wrong means a
painful migration later (see the recovery note below).

- Read the spec from the video's `animations/manim.cfg`: `pixel_width` ×
  `pixel_height` and `frame_rate`. Every video so far is **1920×1080**; fps is
  per-video — **Battleship 30, Yahtzee 60**, and **60 for every video going
  forward** unless that video's `manim.cfg` says otherwise.
- In DaVinci, on a **fresh project, before importing**: `File → Project Settings →
  Master Settings →` **Timeline resolution 1920×1080**, **Timeline frame rate =
  that fps**.
- Why it matters: renders are silent `.mp4`s at that fps; if the timeline fps
  doesn't match, smooth motion judders (60→24 is the worst — uneven), and you won't
  notice until export.

**If the project is ALREADY the wrong frame rate** (media imported, so it's locked)
— you can't flip it; migrate to a new timeline:
1. `File → New Timeline`, uncheck *Use Project Settings* → **Format** tab → set the
   correct **Timeline Frame Rate** → Create. (If it's still greyed, make a
   brand-new *project* at the right fps and re-import — the media's already on disk.)
2. Copy all clips from the old timeline (**Cmd+A → Cmd+C**) and paste into the new
   one. Expect two side effects, both fixable:
   - **Audio drifts / levels get messed up.** Don't fix it clip-by-clip: from the
     OLD (correct) timeline, `Deliver → Format: Wave` (Linear PCM, 24-bit, Entire
     Timeline) to bounce the whole mix to one `.wav`; drop that on a fresh audio
     track at frame 0 in the new timeline. Audio is sample-based, so it's immune to
     the frame-grid change.
   - **A few-frame gaps appear at some cuts** (clip starts snapped to the new frame
     grid → black slivers). **Lock the audio track**, step the playhead cut-to-cut
     with the **↓/↑ arrows**, and close each gap by trimming a neighbouring clip
     edge (a few frames of hold is invisible). Do NOT ripple-close — it shifts
     everything against the audio anchor.

(This recovery is the Yahtzee 24→60 fix, 2026-07 — captured so it never has to be
re-derived.)

### Verified project settings (reference)

Read directly from the **Hangman** project via the Resolve scripting API
(DaVinci Resolve **Studio 21.0.4**, 2026-08-24). This is the checklist a new
project should match; values are the same across videos **except fps** (per
`manim.cfg`).

**Format / timeline**
- Timeline **and** output resolution **1920×1080**, pixel aspect **square**.
- Timeline + playback frame rate = the video's `manim.cfg` `frame_rate`
  (Hangman **60**).
- Audio sample rate **48 kHz** (matches the Fairlight/mic rate in step 1's VO notes).

**Track layout** (per timeline)
- **1 video track** (`Video 1`); **3 mono audio tracks** (`Audio 1/2/3`).
- Track **roles and fader levels are NOT readable via the API** — the −20 dB
  music trims and which track is VO vs music/footage live in the project/template
  and must be set by hand (see gaps below).

**Color** — **DaVinci YRGB**, *not* colour-managed (`isAutoColorManage` off);
timeline + output colour space **Rec.709 (Scene)**. Standard SDR path.

**Delivery** — current render format/codec is **QuickTime `.mov` / H.264**
(matches the shipped `<Video>.mov` in step 4). Built-in presets **"H.264 Master"**
and **"YouTube - 1080p"** are also available as starting points.

**Per-project paths — CHECK THESE whenever you clone/duplicate a project.** They
do **not** auto-update, and in Hangman two were still pointing at the **battleship**
folder (a duplicated-template leftover):
- **Gallery stills** (`colorGalleryStillsLocation`) — was `…/battleship/.gallery`.
  Should be this video's own folder, or PowerGrades/stills you grab save into
  battleship instead of here.
- **Cache clips** (`perfCacheClipsLocation`) — was `…/battleship/CacheClip`. Same
  issue; render cache lands in the battleship folder.
- Media location (`projectMediaLocation`) was correct (this video's repo).

**Verify:** working luminance shows **"HDR 1000"** on an SDR Rec.709 project —
almost certainly an inert template default under YRGB, but confirm HDR wasn't
intended.

## 2. The pieces (where everything lives)

Everything here is a large binary, so it's **gitignored — local, not synced**
(only the folders + their READMEs are tracked):

- **manim renders** — `animations/**/media/videos/**/*.mp4`, produced by `render`.
  These are silent **unless the scene calls `self.sfx(...)`**, in which case the clip
  carries its sound effects baked in as an AAC track (see "Sound effects" below).
  Voiceover and music are still added in DaVinci either way.
- **voiceover** — **recorded directly in DaVinci** onto an audio track (see
  "Recording the voiceover" below); no external DAW export step. (Battleship's
  older per-scene `*.wav` + Audacity `audio.aup3` workflow is superseded.)
- **music** — `music/` (video root): background track(s), `*.mp3`/`*.wav`.
- **footage** — `footage/` (video root): the NON-manim clips (talking-head
  segments `THA`–`THL`, b-roll, screen recordings), `*.mp4`/`*.mov`.

### Recording the voiceover (directly in DaVinci)

The VO is recorded onto an audio track in DaVinci — no external DAW. **Confirm
the timeline is the right fps/resolution (step 1) BEFORE recording**, so takes
land on the correct frame grid.

One-time setup (per project):
1. Add a VO audio track: right-click the timeline audio-track header → **Add
   Track → Mono** (mono for a single mic).
2. **Patch the mic input** *(hardware-dependent — adjust to your interface)*:
   **Fairlight** page → open the **Mixer** (top-right) → on the VO track's
   channel strip, click the **Input** slot at the top → **Input…** → pick your
   mic / audio interface as the source. **Redo this at the start of every session**:
   step 8 unpatches it so the Dialogue Leveler can run.

Each recording session:
3. **Arm the track**: click the **R** (record-enable) on that track's header (goes red).
   The channel meter only shows the **live input** when the track is armed.
4. Check levels while talking — aim for peaks around **−12 to −6 dB** (never clipping).
5. Move the playhead to the take's start point.
6. Press the round red **Record** in the transport → speak → **Stop**. The clip
   records onto the armed track at the playhead.
7. **Disarm** (click **R** off) when finished so a stray Record can't overwrite.
8. **Unpatch the input and turn the Dialogue Leveler back on**: on the Voice strip set
   **Input** to **No Input**, then click its `Dial Lev` (Track FX) so it shows yellow.

**A track with an input patched cannot run Track FX** (found 2026-11-11, Resolve
Studio 21). Patching the mic to Voice switches its Dialogue Leveler off (the slot shows
`Dial Lev` grey and italic), and clicking it gives "Routing error: Cannot apply a TrackFX
to a channel with an input source". So the leveler is OFF while recording, and the input
is patched again (step 2) at the start of each session, after step 8 unpatched it. Takes
are recorded raw either way; only playback while patched is unlevelled. Grey italic =
bypassed, yellow = on, in that slot.

**Mic + monitoring (Shure MV7+) — the house setup (the user's call, 2026-10-04):**
- The mic is a **Shure MV7+** (USB), used as the INPUT only: **System Settings →
  Sound → Input = Shure MV7+**. **Headphones plug into the COMPUTER**, and the Output
  is those headphones. Do NOT route output through the mic's own headphone jack —
  an earlier version of this doc prescribed that, and it is not the setup.
- **Why the order matters:** DaVinci binds its audio devices **at launch** and can
  **drop the mic input when the macOS device set changes mid-session** — plugging or
  unplugging headphones, a mute/unmute, or replugging USB (symptoms: meter freezes,
  or a rhythmic **click ~once/sec**). So **plug in the mic AND the headphones and set
  Input first, launch DaVinci LAST, then don't touch the hardware.** If it does drop:
  re-patch the input (step 2), or quit+relaunch DaVinci.
- **MV7+ red LED = MUTED** (easy to hit the touch panel by accident); tap the mute
  icon to clear it. The touch panel also controls mic gain — lock it in the **Shure MOTIV** app to avoid accidental taps.
  Match sample rates (Audio MIDI Setup device = DaVinci Fairlight rate = **48 kHz**).

**Talking heads (RØDE Wireless GO + iPhone + RØDE Capture) — the house setup
(recorded 2026-10-04 from the user's own screenshots):**
- **Kit:** a RØDE **Wireless GO** receiver (RX) with **two transmitters** (TX 1, TX 2),
  all on firmware **2.0.8**. Recorded on the user's **iPhone 13 mini** (the user's
  recollection, 2026-10-31) in the **RØDE Capture** app,
  **held horizontally**, then **AirDropped** to the laptop.
- **The GO's settings live ON THE DEVICES**, changed in **RODE Central on the iPhone**
  (not on any computer), so a new laptop needs nothing for them. RODE Central on a
  computer is only needed to copy the transmitters' on-board backup recordings off over
  USB — not done yet.
- **Receiver (RX):** Channel Routing **Merged** (both transmitters into one track; no
  Safety channel) · Output Gain Mode **Manual, −12 dB** · Ø button **Record** (starts and
  stops on-board recording on the transmitters) · Auto-dim **off** · Plug-in Detect **on**.
- **Each transmitter (TX 1 and TX 2, identical):** On-board Recording **Always** (a backup
  copy whenever it is on) · High-pass Filter **on, 75 Hz** · GainAssist **Auto** · Ø button
  **Mute** · LEDs **Bright** · Timeout (auto power-off) **on**.
- **RØDE Capture:** **FHD**, **60 fps** (matches the 60 fps timelines), lens **1x**;
  Flash, Selfie Light, Countdown and NDI Cast **off**; **Video Combined** on.
- **Connection:** the **receiver is plugged into the iPhone by cable**, and **one
  transmitter**, with a **lav mic** plugged into it, is worn by the user (not Capture's
  "Direct Connect to TX"). With the receiver unplugged, Capture falls back to **iPhone
  Microphone** — so **check the mic icon shows the GO before every take**, or the phone's
  built-in mic is what gets recorded.

**Talking heads, NEW CAMERA (Fujifilm X-M5), first shoot planned 2026-11-15:**
- **Kit (from the order emails, 2026-11-14):** a **Fujifilm X-M5** with the **XC 15-45mm
  f/3.5-5.6 OIS PZ** kit lens, black, bought **used (Open Box) from Adorama**, delivered
  2026-11-11; the listing gave a 30-day money-back guarantee and a 1-year warranty. An
  earlier Amazon order for the same kit was cancelled. The user also has a strap and two
  spare batteries (the user's words). A $29.39 Amazon "Camera Accessories" order
  (2026-11-02) is not named in its emails; it is UNRECORDED which accessory it was.
- **The plan: the camera is a USB WEBCAM, so the file lands on the Mac** (chosen in the
  2026-11-06 camera conversation over recording to a card). It replaces the iPhone's
  mount-plug-AirDrop routine; the SD card is a fallback only.
- **Camera setup, once** (Fujifilm's X-M5 manual, "Using the camera as a webcam"):
  in the network/USB setting menu, **USB POWER SUPPLY/COMM SETTING** = **AUTO** or **POWER
  SUPPLY OFF/COMM ON**; **CONNECTION MODE** = **USB WEBCAM**. Then connect by USB-C, turn the
  camera on, and pick it as the video source in the recording app. Also turn auto
  power-off off.
- **Record in OBS, not QuickTime**: OBS gives each audio source a fixed **Sync Offset**,
  which the second audio route below needs.
- **Audio, two routes:** (1) the Wireless GO receiver into the camera's 3.5 mm mic input,
  if the X-M5 sends that audio over USB; (2) otherwise the receiver into the Mac as a USB mic,
  with a one-time OBS sync offset measured from a clap.
- **UNCONFIRMED, to settle in the day-one test (inside the return window):** whether
  webcam mode runs on USB power or drains the battery ("AUTO" switches between power and data;
  "POWER SUPPLY OFF/COMM ON" draws no power); whether audio comes over USB; heat over an hour
  of webcam use. Test: an hour of webcam recording, a clap for sync, a check for a heat
  warning. A USB-C dummy battery (NP-W126S size) is the fallback for power; none was
  confirmed to fit the X-M5.
- The box listed no USB cable: the camera-to-Mac cable is a USB-C one rated USB 3.2.
- **Do not mix cameras within one video**: iPhone and X-M5 footage differ in colour and
  blur. Start the X-M5 on a fresh video, or re-record that video's talking heads.
- **Framing (the user's setup, 2026-11-15):** zoom at **26 mm**, the tripod **fully
  extended**, standing in front of the table, which is backed against the wall.
- **Audio route used on 2026-11-15: route (2)**, the receiver into the Mac by USB-C. The
  only 3.5 mm cable on hand is **TRRS** (three rings on each end, a phone headset cable),
  which is wrong for the camera's mic jack. A **TRS** cable (two rings, e.g. RØDE SC2) would
  allow route (1). OBS is installed from the Brewfile.
- **OBS settings that work (2026-11-15):** Video 1920x1080 canvas and output, 60 fps; Audio
  48 kHz, Desktop Audio Disabled, Mic/Aux = `Wireless GO RX`; Output Simple, High Quality,
  Hybrid MP4, Hardware (Apple, H.264), path `<video>/footage/`; source = Video Capture
  Device, `FUJIFILM X-M5`, preset 1920x1080, then Transform, Fit to screen.
- **Sync Offset on Mic/Aux: 100 ms** (Advanced Audio Properties). MEASURED from clap tests:
  with no offset the picture trailed the sound by ~95 ms (sound 13.29 s, hands meeting
  ~13.38 s); with 100 ms the clap lands within one 60 fps frame. Clap at the start of each
  take anyway. Speech peaked only around −24 to −30 dB on the first test (the clap reached
  −1 dB): clip the lav closer, or raise the receiver's −12 dB output gain.
- **FIRST SHOOT, 2026-11-15: ABANDONED for the iPhone.** Findings, measured from test files:
  - **Cable:** the first USB-C cable linked at **480 Mb/s (USB 2.0)** and gave ~20 fps; a
    second linked at **10 Gb/s**. Check with `system_profiler SPUSBHostDataType` (the X-M5's
    `Link Speed`). Keep the 10 Gb/s cable for the camera.
  - **Frame rate is stuck near 30 (~33 new frames/s) at 1080p59.94**, even under a bright lamp,
    so it is NOT light. Retailers and reviews (Wex, Park Cameras, Cameralabs, RTINGS) advertise
    the X-M5 as a **4K/60p UVC webcam**; nothing found states its 1080p webcam rate. UNTESTED:
    OBS with the 3840x2160 59.94 input format, and QuickTime (High = 720p60) saved and measured,
    to tell a 1080p camera limit from an OBS limit.
  - **OBS froze** the feed after a few minutes, twice, while the camera stayed connected and
    QuickTime then showed it live. Reselecting the Device resets Input format to 3840x2160.
    The source's device ID follows the Mac USB PORT, so a different port loses its settings.
  - **Grain is light:** dim room = grainy; under a bright lamp the picture is clean. The kit
    lens is f/3.5-5.6. Bright primes priced 2026-11-15: XF 23mm f/2 R WR ~$499 new
    (~$350-430 used); XF 23mm f/1.4 R LM WR ~$1,050 (~$735-860 used). A lens fixes grain only,
    not the frame rate, freezes or heat.
  - **Heat:** overheated twice in ~1.5 h of streaming (Standard limit; once on 4K input). Now set:
    AUTO POWER OFF TEMP = HIGH (SET UP, POWER MANAGEMENT). FAN-001 is Fujifilm's fan for it.
    No DC coupler is listed for the X-M5 (the CP-W126 list omits it).
  - **Camera settings now:** movie mode, SHOOTING MODE = PROGRAM AE, MOVIE MODE FHD 59.94P,
    USB POWER SUPPLY/COMM SETTING = POWER SUPPLY OFF/COMM ON (changed from AUTO; the freezes
    began after, cause unproven). Setup tabs grey out while USB is connected.
  - Return window ends about 2026-12-11 (30 days from the 2026-11-11 delivery).

**The voice chain — the house settings, IN THE TEMPLATE (Wordle's, recorded 2026-11-14 from
the user's screenshots of the Wordle and WheelOfFortune mixers):**
- Everything spoken goes on the **Voice** track: the MV7+ recordings AND the talking heads'
  audio (the scripting API cannot change a clip's volume, so the levelling lives on the
  track).
- **Voice track:** fader **+10**; Order **DY FX EQ** (the gate BEFORE the leveler, so the gate
  sees the raw breaths rather than ones "Lift soft dialogue" has already raised).
  - **Dynamics** (double-click the strip's graph), preset "Dialog - Basic", edited:
    **Gate** on: Threshold **-30.0**, Range 60.0, Ratio 1:1.1, Attack 5.0, Hold 150, Release
    300. **Compressor off.** **Limiter on**, Threshold **-1.0** (Attack 0.71, Hold 0, Release 93).
  - **Track FX: AI Dialogue Leveler** on (`Dial Lev` yellow): **Optimize moderate levels**;
    Reduce loud dialogue, Lift soft dialogue and Background reduction all on; Output Gain
    **6.0**.
- **Other faders** as WheelOfFortune has them (2026-11-14): SFX 0.0, Music -10, Music 2 -10,
  Bus 1 0.0. The SFX track's `Dial Lev` stays bypassed (it would treat sound effects as speech).
- **It is a LEVELLER, not a loudness target** — check the Loudness meter afterwards and still
  set the master to ≈ −14 LUFS (§ Audio loudness).
- **The gate's −30 assumes recordings as loud as the main videos' (about −25 LUFS raw).** A
  quieter session falls under it: the gate runs BEFORE the leveller, so soft words and
  sentence ends get cut and the voice "goes very quiet in places". WheelOfFortune Bonus's
  talking heads measured −32 to −37 LUFS raw (EBU R128, 2026-11-19), steady within each
  file, and the user LOWERED that project's gate threshold (about −38), which fixed it. So
  that project differs from the template on purpose: do not rebuild the template from it.
  Check a new session's raw level first (`ffmpeg -i <clip> -map 0:a -af ebur128 -f null -`,
  the closing `I:`); if it is well under −25, lower the gate or normalize the clips up
  (Normalize Audio Levels, ITU-R BS.1770-4, about −25 LKFS, Independent) before mixing.

**THE TEMPLATE CARRIES ALL OF THIS — keep it current (2026-11-14).** Every new project is
made from `dotclaude/resolve/TEMPLATE-60fps.drp` (`new_project.py`), and none of the above can
be set by script. **When a project's sound has been changed for good, rebuild the template
from it:**

    python3 <dotclaude>/resolve/update_template.py <Project>

(run with a video venv's python; it saves and reopens the open project, never touches the
source, and leaves a clean template: one empty timeline, no media), then commit the `.drp` to
dotclaude. Projects made earlier keep their old settings: change them by hand, or delete and
recreate an empty one (`new_project.py "<Name>" <repo> 60 --return`).
- **Why this exists:** the template was rebuilt from Hangman on 2026-10-04 and nothing after
  it went back in, so every project since (WheelOfFortune, the Minesweeper ones) started with
  Hangman's sound while Wordle's tuned chain lived only in Wordle: WheelOfFortune's voice came
  out ~14 dB quieter (fader 0, leveler +2) with more breath (gate at -40, leveler before the
  gate). The template was rebuilt from WheelOfFortune once it matched Wordle, and Minesweeper,
  Minesweeper Bonus and WheelOfFortune Bonus (all empty) were recreated from it.

## 3. Assemble (DaVinci Resolve)

Lay the timeline: the manim renders + talking-head footage on the video track,
voiceover + music on the audio tracks, cut to match the script order. *(This
step is the least documented — refine as needed.)*

- Keep a **project backup**: `File → Export Project` → `.drp`. This is the
  editable project (Battleship keeps these in `Resolve Project Backups/`). It is
  **NOT** the deliverable and is **never uploaded** — it only reopens in DaVinci.

### Edit clips — `render NN --stills` (anim + stretchable stills, auto-swap)

The house workflow for laying scenes into DaVinci and keeping them in sync with
re-renders. **Supersedes the `--padded` copies** (still available) — exact clips +
stretchable stills remove the need to trim.

- **`render NN<label> --stills`** (e.g. `render 04d --stills`, or a range
  `render 04d- --stills` — same targeting as `--padded`) writes, into a flat
  **`edit_clips/`** at the repo root (gitignored):
  - the subscene's **animation** clip, **trimmed of the 1s framework hold at each end**
    so it starts as its animation starts and ends as its animation and sound end (a
    frame-exact re-encode at CRF 12 / MP3 192k; the render in `media/` keeps its holds,
    which only the whole-scene stitch uses). A sound still ringing when the animation
    ends is NOT cut: the clip holds its last frame until the sound has died away
    (below −60 dBFS), at most to the end of the render's trailing hold;
  - a **leading still** PNG of its first held frame (`NN<label>_<method>_still.png`),
    which is the hold BEFORE that subscene (the same image as the previous subscene's
    last frame);
  - and for the scene's **last** subscene, a **closing still** under the NEXT letter
    (`NN<next>_scene_end_still.png`) — the hold after everything.
- **Only SUBSCENES are staged, never the whole-scene file** — so
  `render NN all --stills` (and `--stills --extract`) sends exactly the subscene clips
  plus the stills before, after and between them, and prints a `skipping` line for the
  full scene.
- **Names sort into timeline order:** `NNa_<m>_still`, `NNa_<m>`, `NNb_<m>_still`,
  `NNb_<m>`, …, `NN<next>_scene_end_still`. Set the media pool to **sort by Name**,
  select all → they lay in order as `[still][anim a][still][anim b]…[end still]`.
  This relies on DaVinci sorting `_` before `.` (observed 2026-10-06). Until then each
  subscene staged a TRAILING still under the same name, plus `NN_lead_still.png`, which
  sorted a still BEFORE its own clip; a re-stage replaces the old files (the
  `.stills_scheme.json` file in the staging dir records which subscenes are staged under
  the current scheme, so an unchanged subscene staged under the old one is re-staged).
- **Stills are the pacing:** stretch a still to hold as long as the VO needs.
  Animation SPEED still lives in manim (`run_time`s → re-render); DWELL/pacing lives
  in the stretched stills.
- **Auto-imported into the Media Pool:** with Resolve open, `--stills` puts each file
  into the **Media Pool** (a per-scene bin named after the scene module), so it appears
  in the left-side master list ready to drag — no manual import. New files are imported;
  already-imported ones are **refreshed in place** on re-render (updating the pool item
  AND any timeline instances), keeping their clean list name. Resolve caches a path
  within a session, so the refresh routes through a hidden `edit_clips/.swap/` copy to
  force a real re-read. Matched by `(scene, @subscene method-name)`, **not the letter**,
  so **re-lettering** (split/merge/remove) is handled automatically.
- **Duration changes** (the common case): the refresh drops new content in at the same
  position/in-point on the timeline; drag the clip's **right edge** to the new length +
  refit the following still.
- **Placement stays manual:** a clip appears in the pool, but you drag it onto the
  timeline yourself the first time (the API can't ripple to insert mid-timeline). A
  **removed/merged** subscene's placed clip is reported: `ORPHAN on timeline: … delete
  this clip in DaVinci`.
- Runs the swap only where Resolve is reachable (the Mac); with Resolve closed / on the
  desktop it just writes the files. Powered by `bpkfigures/davinci.py`.

### Footage — `python -m bpkfigures.footage <tree> [--timeline]`
Recorded segments go into DaVinci through `bpkfigures/footage.py`: the main video's
`footage/` into `<Video>`, the bonus video's `bonus/footage/` into `<Video> Bonus`,
each into a `Footage` bin. `--timeline` appends every clip not yet on the open
timeline to its end, in NAME order (so name segments `A_...`, `B_...`). A clip already
imported or placed is left alone, so it is safe to re-run after adding one.

**A sponsor read (or any self-contained segment) is a SEGMENT**, kept apart from the
talking heads and built on its own timeline:

    <video>/footage/ad/A_....mov, B_....mov   the recorded clips, letter = play order
    <video>/footage/ad/stock/                 stock footage (any media type)
    <video>/footage/ad/logos/                 the sponsor's logos, QR code, etc.

`python -m bpkfigures.footage animations --segment ad --timeline` (from the video root)
imports everything into an `Ad` bin (sub-bins `Ad/stock`, `Ad/logos`, one per
subfolder) and puts the top-level clips, in name order, on a timeline called `Ad`,
never on the main edit; the open timeline is put back.

**The `Ad` timeline is built with the MAIN timeline's track layout** (Voice, SFX,
Music, Music 2 and V1-V3, same order, same mono/stereo), so whatever sits on its
track N goes back onto the main edit's track N, and the Voice track's Dialogue
Leveler applies to your speech when it returns. The camera audio goes on Voice, and
so does any voiceover recorded for the ad: delete the camera audio where the
voiceover replaces it, as on the main timeline. **No extra tracks** (the user's call,
2026-12-01). Every run of the command checks the layout and prints a `LAYOUT` line
for any track that differs from the main timeline, including one it does not have.
Re-runs only append clips new to the Media Pool; a clip taken off `Ad` stays off.

Re-run it after adding stock or logos: only new files are imported. Cut the ad on the
`Ad` timeline, then drag that timeline from the Media Pool into the main edit where the
read plays (it lands as one nested clip; Resolve can also decompose it in place). How
Resolve matches tracks when a timeline is pasted or decomposed into another is NOT yet
verified (the scripting API can do neither); check where everything lands the first
time. First used for wheel-of-fortune's Displate read (2026-12-01); the Wordle 80,000
Hours read was animated scenes, no footage.

**The "AD" + sponsor-logo overlay** is one transparent PNG from
`python -m bpkfigures.ad_overlay <logo.png> --out footage/ad/overlay/ad_overlay_<sponsor>.png`
(from the video root): "AD" top-left and the logo top-right, black, NOTHING behind
them (the user's call, 2026-12-02), Inter Bold. **The logo goes exactly where the
sponsor's own stock footage puts it** (the user's call): `--logo-width`,
`--logo-right`, `--logo-top`, in pixels of 1920x1080. The defaults are Displate's,
measured from its `Custom_Displate_How_To_Make.mp4` (the "Metal Posters" logo, 244 px
wide, 136 px from the right, 110 px from the top); a new sponsor's are measured the
same way (the module docstring says how). "AD" mirrors it from the left edge, on the
logo's centre line. Give it the sponsor's BLACK logo on a transparent background
(Displate's `01_Logo_claim/PNG/Displate_Logo_Descriptor.png`). Re-run the footage command to import it into `Ad/overlay`,
put it on Video 2 of `Ad`, and drag its right edge to the end of the read: a still is
placed 5 s long and the scripting API cannot lengthen it. `--preview <frame.png>`
writes it over a frame to look at first. A changed overlay gets a NEW file name, since
Resolve caches media by path.

**The QR overlay** is a second transparent PNG, for while the read mentions the code:
`python -m bpkfigures.qr_overlay <url> --caption "<text>" --out footage/ad/overlay/qr_<name>.png`.
A black code on a white square (the quiet zone scanners need) with a black Inter Bold
caption under it, in the BOTTOM-RIGHT corner (the user's call, 2026-12-02), mirroring
the logo: the same right margin, and as far from the bottom as the logo is from the top.
When the sponsor SUPPLIES the code (their artwork, a logo in the middle), place theirs
instead of generating one: `--image <their.png>` in place of the url. It is kept as
given, with its own background widened to a 4-module quiet zone, and scaled to
`--size`. wheel-of-fortune's Displate code (2026-12-06) took the filler's exact box:
`--image footage/ad/logos/qr_ballpark_from_displate.png --size 231 --bottom 150 --out
footage/ad/overlay/qr_displate_ballpark.png` (no caption).

**The offer overlay** is a block of text in the BOTTOM-LEFT corner, opposite the QR:
`python -m bpkfigures.text_overlay --row "1-2 Displates|26% off" --row "3+ Displates|36% off" --row "1/e|36.8%" --out footage/ad/overlay/offer_<name>.png`.
One `--row` per line, `|` between columns (the columns line up), black Inter Bold on a
white tab that runs in from the frame's left edge (the user's call, 2026-12-02;
`--no-panel` drops it), the text drawn exactly as given. Versions that cut into each
other (with and without a line) mark the left-out line with a leading `~`: it is
measured but not drawn, so the other lines and the tab stay put. Compare two such
versions on their RGB channels: an RGBA difference only sees the alpha, which a solid
tab makes equal.
`--top <px>` anchors the tab's top edge instead, a row with no `|` is a heading across
all columns, and a row with a leading `+` is ADDED to the version without it: the tab's
top stays put, and the rows below it and the tab's bottom move down (the user's call).
`--label-from <ad_overlay.png> --cover x0,y0,x1,y1` adds a second, small tab at the top
left carrying the AD overlay's own "AD", pixel for pixel in its place, just big enough
to cover that box; with no `--row` it is the only thing drawn. wheel-of-fortune's
updated Displate discounts (2026-12-09) are three overlays over the stock footage's
out-of-date "UP TO 36% OFF!" badge (x 0-325, y 95-255), each with `--label-from
footage/ad/overlay/ad_overlay_displate.png --cover 0,95,325,255`:
`offer_displate_v2_ad.png` (the AD tab alone), `offer_displate_v2_discounts.png` (+ `--row
"Discounts have been updated!" --row "1 Displate|27% off" --row "2 Displates|32% off"
--row "3-4 Displates|37% off" --row "5+ Displates|42% off"`), and
`offer_displate_v2_1e.png` (the same with `--row "+1/e|37%"` before the 3-4 row).

To swap a new version of an overlay into a clip already placed and timed, use
Resolve's Replace edit rather than deleting and re-placing: playhead over the placed
clip, the new PNG in the source viewer, **F11** (keeps the placed clip's length). Not
checked against the Resolve 21 manual. The code comes from macOS
Core Image (`bpkfigures/qr_png.swift`), so it runs on the Macs only. Check a new one
scans: it should read back as its URL (wheel-of-fortune's filler,
`qr_displate_filler.png`, decodes to `https://displate.com`).

### Bonus video graphics — `edit_clips_bonus/` and the `Bonus` bin
Bonus graphics (see `CLAUDE.md` § Bonus graphics) are `@still` PNGs rendered from
`<video>/bonus/scenes/` with `render 01<letter> --stills`. They stage into
`edit_clips_bonus/` and land in a single **`Bonus`** Media Pool bin of whichever
project is open, refreshed in place on re-render, exactly like the main clips.

**Every clip is checked against the open project.** Main-tree clips import only into
`<Video>` (e.g. `Wordle`) and bonus clips only into `<Video> Bonus`; with any other
project open the file is staged and QUEUED, and the render says so. Opening the right
project and rendering anything from that tree, or running `render --pending`, imports
the queue. `render NNx --stills --switch` imports right away by opening the clip's
project and reopening yours afterwards (both are saved; undo history across the
switch is untested). A project with a
non-standard name is declared in `<tree>/davinci_project`.

### Clips of subscenes that no longer exist
When a scene is staged, any media-pool clip of that scene whose `@subscene` method no
longer exists (renamed, merged into another, removed) is **deleted from the media
pool**, so a re-lettered scene never shows two `07t` clips. A clip still placed on a
timeline is left and reported as an ORPHAN instead — delete it from the edit by hand.

### Sound effects — baked into the clip, not a separate file

A scene calls `self.sfx("name")` beside the animation it belongs to, and the effect is
muxed into that subscene's mp4. Nothing extra is staged: `--stills` byte-copies the
clip, so the audio arrives in `edit_clips/` and then the Media Pool already in sync,
and a re-render swaps the new audio in with the video.

- **The library is `music-library/sfx/`** — the same private repo as the music, and for
  the same licensing reason. Files are **48 kHz mono 16-bit PCM `.wav`**, head silence
  trimmed, **peak-normalized once at author time** so a baked effect arrives at a
  consistent level. **Add one with `python -m bpkfigures.sfx_import <file>`**, which
  converts to spec and prints the `catalog.md` row; a stock download is never to spec.
- **Effects are PEAK-normalized, not LUFS** — deliberately. The loudness standard
  measures in 400 ms blocks, so a short effect is shorter than one block and hitting an
  integrated target means cranking it enormously (the same mechanism as the Cmd+A
  hazard below). The few effects that still sit wrong take a `gain=` in dB at the call
  site, which is a better division than making one algorithm handle every effect.
- **Give sfx their own audio track, and set the track targeting before the first
  sounded clip lands.** A clip with audio drags it onto an audio track, and the three
  MONO tracks are already spoken for by VO and music. The shared Resolve template
  (`dotclaude/resolve/TEMPLATE-60fps.drp`, 2026-10-04) lays this out so a plain drag
  routes itself: **talking heads go on V1, and their audio drops onto A1 Voice; manim
  clips go on V2, and their sound effects drop onto A2 `SFX` (stereo)**; A3/A4 are
  Music. Dropping a manim clip on V1 puts its effects on Voice, where the gate chops
  their tails.
- **A project made before 2026-10-04 has NO SFX track** (the template gained it then,
  and nothing updates an existing project), so its effects drop onto Music, whose fader
  is at −20 dB (wheel-of-fortune, found 2026-11-12). Add a **stereo** audio track named
  `SFX` at **A2** (a script can: `timeline.AddTrack("audio", {"audioType": "stereo",
  "index": 2})` then `SetTrackName("audio", 2, "SFX")`), set its fader **by hand**, and
  drag any effects already on Music onto it. `render --stills` now warns, in its
  end-of-run summary, whenever the open timeline has no track named SFX.
- **The SFX fader sits at −10 dB** (the user's call, 2026-11-12, after trying −20 like Music; the
  template carries it from that date). A project made before then has SFX at 0 dB:
  set it by hand on the Fairlight mixer. No script can: the API cannot read or set a
  fader, and the template stores the levels in a compressed binary blob. To change the
  template's levels, import it as a temporary project, set them, `ExportProject` it back
  (Resolve appends `.drp` to the path given), and delete the temporary project.
- **A sound over a DWELL cannot come from manim.** Dwell is a stretched still whose
  length does not exist until you set it in the edit, so anything playing across a hold
  is a DaVinci-track effect. manim owns sound INSIDE an animation clip only.
- **Cues belong on an animation beat, not in the 1s hold at either end.** A cue in the
  TRAILING hold is dropped from `render NN all` (the stitch trims exactly that second
  off every clip but the last) and sits under a silent stretched still in the edit;
  the render warns when one lands there.
- `render … --no-sfx` renders the same scene without them. (Not `--no-sound`, which is
  the render-finished chime on this machine and never touches the media.)

### Audio loudness — make it consistent AND match YouTube

Mix to **LUFS** (perceived loudness), not peak volume. **YouTube plays back at
≈ −14 LUFS integrated and only turns LOUDER uploads DOWN — it never turns a quiet
one UP.** So a mix under −14 just stays quiet (the "why is my video quieter than
everyone else's" symptom). Target **≈ −14 LUFS integrated** for the final mix.

1. **Match every dialogue clip to each other** (fixes talking-heads-quieter-than-VO):
   select **the dialogue clips explicitly** — **do NOT Cmd+A** once any manim render
   carries sound effects. Cmd+A was safe only while every render was silent (a silent
   clip is skipped automatically); a clip with an sfx track is NOT skipped, and
   normalizing a 150 ms click to −16 LUFS **integrated** makes it enormously loud.
   The symptom shows up nowhere near the cause, so select deliberately. Then
   **right-click → Normalize Audio Levels…**, and set:
   - **Normalization Mode: ITU-R BS.1770-4**
   - **Target Loudness: −16 LKFS** (LKFS = LUFS; −16 is the per-clip working level,
     leaving headroom under the −14 master target)
   - **Target Level: −2.0 dBTP** (true-peak ceiling — leave as-is)
   - **Set Level: INDEPENDENT** — the critical one: normalizes EACH clip separately
     to the target so all sources land at the same loudness. *Relative* applies one
     shared gain and would PRESERVE the mismatch — not what you want.
2. **Lift the whole mix to YouTube level:** on the **Fairlight** page watch the
   **Loudness** meter (read **Integrated / I**), put a **Limiter** on the Master /
   Bus 1 with a **−1 dBTP** true-peak ceiling, and nudge the **master fader** until
   Integrated reads **≈ −14 LUFS** over a representative play-through.
3. **Music sits under dialogue:** roughly **−23 LUFS or lower**, ducked a few dB
   further under speech.

### Sending a draft to a collaborator (e.g. the composer) — 2026-11-14
- **Send a rendered video, not the DaVinci project.** A `.drp` holds no media (every clip
  would be missing on their machine); a Project Archive (Project Manager > right-click >
  Export Project Archive) does, ~1.7 GB for WheelOfFortune, but needs DaVinci, and a composer
  works in a DAW against a picture file plus audio. Offer the archive only if they ask.
- **Render it:** `python3 <dotclaude>/resolve/composer_draft.py` (a video venv's python), with
  the project open. H.264 MP4, 1080p, the timeline's fps, the record timecode burned in at
  the bottom (the "Timecode" data burn-in preset, applied to that render only), into
  `<repo>/drafts/<Project> draft <date>.mp4` (git-ignored). The Deliver page's settings are
  saved and restored around it. DaVinci is busy while it renders.
- **Upload it:** `<dotclaude>/upload-draft.sh` inside the video repo puts the newest draft in
  `Drafts/<Video>/` in the "Ballpark Figures" Drive folder (the one holding Scripts/ and
  Data/) and prints its link, signing in as the other Drive tools do (`tools/gauth.py`). It
  shares it with NOBODY.
- **Share it:** share that video's Drafts folder with them once (Viewer); each later draft
  lands in it with its date. Sharing is always a deliberate step. (An unlisted YouTube
  upload also works for watching; never Public.)
- Mute any temp music first if they should not hear it (WheelOfFortune has none).
- **Every export made to SEND to someone goes in `<repo>/drafts/`**, a sponsor's review
  clip of the ad included, never the repo root (the user, 2026-12-10). The root holds the
  video's own deliverables (`<Video>.mov`).

## 4. Export the video (Deliver page)

Deliver → Custom Export, then **Add to Render Queue → Render All**. Settings that
match Battleship's shipped `.mov`:

| Setting | Value |
| --- | --- |
| Format | **QuickTime** (`.mov`) |
| Video codec | **H.264** |
| Resolution | **1920×1080** (match the timeline) |
| Frame rate | **match the video's `animations/manim.cfg` `frame_rate`** — Battleship **30**, Yahtzee **60** |
| Audio | **Export Audio** on; Linear PCM (Resolve's QuickTime default — Battleship: PCM 24-bit / 48 kHz / stereo) |
| Range | **Entire Timeline** |
| Location | the **video repo root** |
| Filename | the video name, e.g. `Yahtzee` → `Yahtzee.mov` |

The export lands at e.g. `Ballpark-Figures/<video>/<Video>.mov` (gitignored, like
Battleship's `Battleship.mov`). H.264 keeps the file ~1 GB; YouTube re-encodes
anyway, so no need for ProRes unless you want a mastering copy.

Gotcha: if you just bounced audio (a `Wave` export), the render settings stay on
**Format: Wave** with **Export Video unchecked** and a small (~MB) size estimate.
Re-check **Export Video**, switch **Format → QuickTime / Codec → H.264**, and
confirm the estimate jumps to **GB** — that's how you know it's exporting video,
not audio.

Sanity-check before rendering: scrub the very start and end of the timeline (no
clipped frames), and confirm audio is present and in sync.

**Check every playback shortcut is undone before the final export:** the Voice
track's **Dialogue Leveler** (and gate) ON if it was bypassed to make playback smoother,
no track left soloed or muted, and a frozen voice track (if one was made) either
matching the live one or swapped back for it. Any of these exports silently. Look for a
red "BEFORE EXPORT" marker at the start of the timeline -- that is where such a
reminder is left.

**A timeline carrying the composer's FINISHED MIX is the exception: its Dialogue Leveler
stays OFF** (the user, 2026-12-06, wheel-of-fortune's "Timeline 1 (6884 mix)"). The mix
is one balanced file with the voice already leveled in it, so the leveler would process
the music and sound effects too. The checks above are for a timeline whose own Voice
track is the voice.

## 5. Publish to YouTube

- **Upload the `.mov`** (the render from step 4) to YouTube Studio — **not** the
  `.drp` (that's a Resolve project file YouTube can't use).
- **Thumbnail**: `render 99a` (the `99thumbnails.py` slot) → a 4K PNG under
  `media/images/**/`; upload that as the thumbnail. Let YouTube do the single
  compression pass — don't pre-compress. (See the "99 = thumbnails" notes in the
  shared `CLAUDE.md`.)

### Upload-form settings — the reusable choices (same every video)

These are the deliberate per-upload settings that carry over from video to video.
The description body, chapters, and the specific tag list are per-video content
(don't reuse those verbatim) — everything below is the standing convention:

- **Category:** Education · **Type:** Real life application.
- **Audience:** *Not* made for kids. **Age restriction:** No. **Paid promotion:** No.
- **AI use:** **No** — stylized `manim` animation + the creator's own voiceover meets
  none of the three disclosure criteria (no real person made to say/do something, no
  altered real footage, no realistic scene that didn't occur). It still must be
  actively selected each time — the form starts blank and won't publish until answered.
- **Video language: English — set it every time.** Auto-dubbing is enabled channel-wide,
  and the source language is the prerequisite for dubbing + auto-captions to generate.
- **Caption certification:** "This content has never aired on television in the U.S."
- **License:** Standard YouTube · Distribution Everywhere · embedding on · publish-to-feed
  + notify subscribers on · remixing video+audio allowed.
- **Comments:** On · Basic moderation · Anyone · Sort by Top · show like count on.
- **A/B title test:** up to 3 title variants, and **each variant can be paired with its
  own thumbnail** (so two entries with the same title text but different thumbnails is a
  valid distinct test, not a duplicate).
- **Description structure** — as the published descriptions actually run (read from
  YouTube 2026-10-10; Hangman is the current form). Check the last published
  description before trusting this list over it:
  1. **Hook** — one or two sentences on what was found.
  2. **Bonus video** — from Wheel of Fortune on, this line is the bonus video's YouTube
     link and there is NO blog-post line (the user, 2026-12-07). Before that it was
     `Blog post: <url>`: Patreon from Hangman, Substack for Battleship and Yahtzee.
  3. **GitHub** — `GitHub: https://github.com/Ballpark-Figures/<video>`. **The repo is
     private until release and is made public AUTOMATICALLY** by the analytics
     `bpka release` job, run at the release time the user gives (see step 6).
  4. **Sources / reference links** — the papers, solvers, prior videos and tools the
     video draws on, one per line with a label (Hangman: Jan Misali's video; Yahtzee:
     the optimal solver and the paper; Battleship: the Datagenetics post).
  5. **Sponsor** — when there is one, its link (the read usually says "linked in the
     description").
  6. **Website** — the video's OWN page, `Website: https://www.ballparkfigur.es/videos/<slug>/`
     (the user's call from Wordle on; Hangman linked the homepage). **The page is created
     AUTOMATICALLY when the video goes public** — PROVIDED THE USER HAS GIVEN CLAUDE THE
     RELEASE TIME, which schedules the analytics job `bpka release` for it (see
     § Release day in the shared CLAUDE.md). For each newly public owned video whose description contains a
     `ballparkfigur.es/videos/<slug>` URL it adds the `website/data/videos.json` entry
     (Cloudflare deploys it) and makes every `github.com/Ballpark-Figures/<repo>` the
     description links public. **That URL is the trigger**: without it nothing happens.
     It matches URLs, not labels, so "Web page:" works as well as "Website:". The bonus
     button is the description's link to an Insignificant Figures video (from Wheel of
     Fortune on; see below), else its first Patreon/Substack URL, never a guess. Anything it
     cannot do (a linked repo that does not exist) emails an alert. Wordle's links were
     broken on release day because this was a manual step; `website/add_video.py` remains
     as the manual fallback only.
  7. **Chapters** — `Chapters:` then `MM:SS Title` lines, first at `00:00`.
- **Tags: worth adding** (the creator confirms they help). Mix per-video topic tags with
  the standing math/CS set — probability, statistics, expected value, dynamic programming,
  algorithms, game theory, combinatorics, math, word games — plus the specific game/topic.

### Insignificant Figures (@ISCFigures) — the bonus channel's upload defaults

Bonus videos go up on Insignificant Figures from Wheel of Fortune on (first upload
2026-12-11). Its **Upload defaults** (Studio, then Settings, then Upload defaults; the
viewer-side youtube.com settings page has no such section) were set 2026-12-06 to match
Ballpark Figures:
- **Basic info:** title and description blank; visibility Private (each upload is set to
  Scheduled); tags `math, probability, statistics, expected value, dynamic programming,
  algorithms, programming, game theory, combinatorics` (the standing set every recent main
  upload carries). Add the topic's own tags per video (Wheel of Fortune: wheel of fortune,
  wheel of fortune strategy, how to win at wheel of fortune, word games).
- **Advanced settings:** Standard YouTube licence; Education; English; "never aired on
  television in the U.S."; comments on, basic moderation.
- Not covered by the defaults, answered per upload: made for kids (No), AI disclosure
  (No), paid promotion (only with a sponsor).
- **The channel is phone-verified** (needed for uploads over 15 minutes and custom
  thumbnails) with a number other than the user's own, because one number verifies at
  most two channels a year and the user's had reached it.
- **The main video's description must carry the bonus video's YouTube link**: the
  release job takes the website's "See the Bonus Video" button from the description's
  link to a PUBLIC Insignificant Figures video (Patreon/Substack is the fallback, which
  is what Wordle's page keeps). Upload the bonus as Scheduled first to get its link.

### Music licensing — Epidemic / Uppbeat, NOT Creator Music

Background music is licensed through **Epidemic Sound** and **Uppbeat** (third-party
services), not YouTube's in-house **Creator Music** library. So on the **Checks** tab,
**ignore the "Are tracks from Creator Music missing? … Add" prompt** — that field is only
for Creator Music tracks and does not apply to Epidemic/Uppbeat.

To avoid a Content ID claim later (the Checks results are not final — claims can surface
post-publish):
- **Epidemic Sound:** confirm the YouTube channel is linked in the Epidemic account, so
  their tracks are whitelisted against Content ID for this channel and any claim auto-clears.
- **Uppbeat:** same channel link, and on the **free tier include the required credit code**
  in the description (paid/premium doesn't require it).

## Quick reference

- **Set the DaVinci project fps + resolution to match `manim.cfg` BEFORE importing**
  (1920×1080, Yahtzee 60 / Battleship 30) — it's locked once media is in.
- Deliverable = **`<Video>.mov`** at the repo root (H.264, 1080p, timeline fps).
- `.drp` = project **backup**, never uploaded.
- Renders carry only their own baked sound effects, if any; voiceover and music are
  added in DaVinci.
- Everything here is local/gitignored — nothing about the finished video is synced
  via git except this doc and the folder READMEs.
