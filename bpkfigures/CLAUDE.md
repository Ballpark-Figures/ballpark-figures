# Ballpark-Figures — shared animation conventions

<!-- canary: each video's CLAUDE.md tells the agent to look for this token. -->
**SHARED-RULES-LOADED** — if an agent cannot see this token in its context, the
video's `@CLAUDE.shared.md` import silently failed and it is running without any
of the rules below. See "Import canary" in that video's `CLAUDE.md`.

Cross-video rules for all videos in this repo (`battleship/`, `yahtzee/`, …).
`bpkfigures/` is the shared package every video imports, so these conventions
load wherever you're working. Video-specific rules live in that video's own
`CLAUDE.md` (e.g. `yahtzee/CLAUDE.md`).

## Following instructions
- **The user ALWAYS drives Claude Code through the VSCode extension, never the bare
  CLI — on every machine, Macs and the WSL desktop alike.** So frame everything in
  VSCode terms (the Claude panel, the `render` alias, the WSL-remote window) and do
  NOT steer them toward `claude` on the command line or assume a terminal-only
  workflow. "Open Claude Code" / "get Claude to take over" means the VSCode
  extension, not a CLI session. (Bit us 2026-10-14: during a WSL desktop recovery the
  agent repeatedly handed over `claude` CLI install/run steps as the way back in; the
  user: "I always use you in vscode" — twice.)
- **Do what the user explicitly asked, in the form they asked for.** When they
  name a file, format, or method ("put it in a CLAUDE.md", "use a tail flag"),
  that exact choice IS the spec — not a suggestion to improve on with your own
  judgment. Implement it literally ("disappear" ≠ "fade", "centered" =
  measure-and-center).
- **When the user asks for something done through a specific tool, app, person or route
  ("get Duet to…", "use X to…") and that route isn't available, say so and stop.** Don't
  build a substitute through another route, even a working one, unless they ask for it.
  (2026-12-14: asked to have Duet check for a reply and send a push, the agent couldn't
  reach Duet and instead set up an in-session email check without asking.)
- **A WARNING THAT A SOURCE IS STALE OR FAILED TO LOAD IS A STOP.** A hook line, a tool's
  output or a file's own banner saying a source is out of date (a script fetch that
  failed, a STALE row, a cache that could not refresh) means that source is WRONG until
  shown otherwise. Before using it, get the current version another way (for the script:
  `fetch-script.sh`, or the Google Docs connector's `read_doc`), or tell the user and
  wait. Never work from it with the warning unmentioned, and never treat a session-start
  warning as background. For the script this is also enforced: a failed fetch blocks
  reads of Script.md (`dotclaude/hooks/stale-script-guard.py`), and a row that failed
  on its own carries a STALE banner in the file.
  (2026-12-21, minesweeper: the session-start fetch said "Script.md is STALE"; the agent
  read it anyway, mentioned nothing, skipped `/build-scene`'s fetch step on the grounds
  that plan mode forbids writes, and planned scene 01 from an old draft that lacked its
  graph beat. One `read_doc` call had the current text.)
- **A request that states a CONVENTION applies EVERYWHERE that convention holds — not
  just the spot in front of you; and "all"/"everywhere"/"2 decimals" means LITERALLY all.**
  The failure mode is treating each message as the smallest local edit that satisfies its
  sentence: the user says "2 decimal places for average misses" and you change only the beat
  you're on, or "cycle through all the candidates" and you cycle one. Before editing, ask
  "is this a one-off or a RULE?" — a format, a behaviour, a layout/motion convention, a
  rounding, a naming — and if it's a rule, apply it to every place it holds AND make that the
  default going forward. When the same rule then forces you to edit many call sites, that is
  itself the signal to CENTRALIZE (see § Reuse over reinvention: one source of truth). Making
  the user come back and say "I meant everywhere" is the tell you scoped it too narrowly.
  (Bit us on hangman scene 05: "all candidates", "2 dp", "bare numbers", "one at a time" each
  had to be repeated because they were first applied to only the current beat.)
- **Disagreeing is fine; silently overriding is NOT.** If you think a different
  approach is better, FLAG IT AND ASK FIRST, then follow the user's decision.
  Willfully deviating from an explicit instruction — even when your alternative
  seems reasonable — is a serious error that can cause major problems later.
  Flagging-then-asking is always acceptable; substituting without asking is not.
  - **EXPLAINING THE DEVIATION AND THEN DOING IT IS NOT ASKING.** "X has to go in B,
    not the A you named, because…" followed by edits to B in the same turn is the
    override with a justification attached — the user gets a decision already made.
    When you think the user's named place, file, scene, method or value is wrong,
    the turn ENDS on the reason and the options (theirs, made to work, first; yours
    second) and a question. No edits to the alternative until they choose.
  - **"It can't be done the way they said" is almost never true — it is "it is harder
    that way."** Before deciding their way is impossible, look for how to MAKE it
    work, and offer that as option one. A constraint you found is information for
    the user's decision, not a licence to make it.
  - The tell: you are writing "so it has to be", "which means it belongs in", or
    "instead" about something the user named, and your next action is an edit.
  - (Bit us 2026-10-07: asked to add a move-up transition "at the start of scene 8",
    the agent decided scene 8 could not reach scene 7's last frame, said so in one
    line, and built it as the last subscene of scene 7 instead. It could have been
    done in scene 8 — show 7's final still as an image and move that up — and the
    user, asked, might have chosen either; they were not asked.)
- **A CHANGED METHOD IS A DECISION FOR THE USER, ASKED AS ONE, BEFORE IT IS BUILT** (the user's
  rule, 2026-12-25). When the method behind something the user designed or asked for is going to
  change (an algorithm, the order work is done in, what a run is guaranteed to produce), tell
  them plainly what changes, why, and what it costs, side by side with their way, and get their
  OK before building it. A design sentence inside a plan, a status report or a question about
  something else is not asking: the user must be able to see that a choice between methods is
  being made, and say no to it.
  - The tell: what you are about to build would answer "how does it work?" differently from how
    the user would answer it.
  - (Bit us 2026-12-25, march-madness's Final Four challenge generator: the user's design worked
    in order of Final Four probability. The agent built probability BANDS instead
    (strict order only between bands, enumeration order inside one), mentioned only as one line
    of a design summary before four questions about stopping and space. The user learned it by
    asking, and was left unsure the method could be justified.)
- **A question followed only by automatic messages is restated in full** (the user's request and
  wording, 2026-12-05). When the agent's message ends on a question and, before the user types
  anything, background tasks finish or other automatic notices arrive, the next message that
  mentions the question repeats it in full with its options, never "the question above is still
  open." Once the user has replied by typing, this rule doesn't apply. (Bit us 2026-12-05: two
  task reports each ended "the Stathead question is still waiting"; the user had not seen it.)
- **IN A QUESTION'S OPTIONS, NAME WHO DOES WHAT AS "CLAUDE" AND "THE USER", NEVER "I" AND
  "YOU"** (the user's request, 2026-11-10). An option is read on its own, out of the
  sentence that framed it, so "You run them" / "I add them" leaves it unclear whose
  pronoun is whose. Write "Claude runs the notebooks", "the user adds the cells".
- **ONE COMMAND, THE ONE THEY ASKED FOR — never append an alternative.** The user
  SCANS for the command block and does not read the prose around it, so every
  command you emit is taken as "the thing I asked for". A second command is
  therefore not a caveat, it is a redirect, and they will run it. When the user
  names a specific input, file, parameter or method, that choice IS the spec, not
  an opening position — they have usually already weighed it against earlier
  results you cannot see.
  - **Distinguish a CORRECTNESS problem from a CHOICE you would make differently.**
    "This code would silently drop results" is YOURS to raise, every time, before
    handing over anything. "A wider parent set would be more complete" is the
    USER'S call — say nothing unless asked. Collapsing the second into the first
    because both feel like "flagging a problem" is exactly the failure.
  - If an alternative genuinely matters, it is ONE sentence with **no command
    attached**, phrased as an offer they must accept ("say the word and I'll give
    you the wider version"). Never put it in runnable form; a fenced block is an
    instruction, whatever the surrounding sentence says.
  - **NO COMMENTS INSIDE A COMMAND THE USER RUNS (the user's call).** A command
    block handed over for the user to run carries ZERO inline comments — no `# ...`
    annotations, no trailing `# what this does` on a line, nothing but the command
    itself. The user copies the block verbatim; comments are noise they did not ask
    for and clutter the paste. Every explanation goes in PROSE before or after the
    block, never inside it. One command, no annotations.
  - **IF A CAVEAT WOULD CHANGE WHETHER THEY RUN IT, WITHHOLD THE COMMAND — never
    put it in prose beside one.** The user SCANS for the command block and runs it;
    the text around it is frequently not read at all. So prose CANNOT carry a
    warning, and a command block handed over IS a recommendation to run it,
    whatever sits next to it. **The test, applied before every command block you
    write: if they run this having read NONE of my text, is that outcome fine?**
    If no, there is no command this turn.
    - **Two kinds of caveat, and only one may travel with a command.** How to READ
      THE RESULT — "INFEASIBLE is expected here", "this is a screen, not a winner",
      "watch the first completions to price it" — does not change whether to run,
      so it rides alongside. Whether to run AT ALL — it would overwrite, clobber or
      resume-skip real data; it needs a code change first; it will take days; it
      does not answer the question asked — means NO COMMAND. State the blocker in a
      sentence or two and end on a question or an offer.
    - **AN APPROXIMATION IN PLACE OF AN EXACT ANSWER IS A DIFFERENT DELIVERABLE,
      NOT A CAVEAT — and "it needs no code change" is not a reason for it, it is
      the tell.** A screen, a beam, a bound, a sample or a lower bound, where the
      user asked for the VALUE, is not the thing they asked for, however plainly
      the prose says so. **Before writing any command block, write one sentence
      naming WHAT ITS OUTPUT WILL BE, and hold it against the user's own words.**
      "The number of words that solve in 5" and "at least N, with M unknown" are
      different KINDS of answer; when the kinds differ there is no command that
      turn — price the exact route and let the user choose it.
      - The sorting failure this exists to catch: the two-kinds-of-caveat test
        above asks you to file a caveat under READ THE RESULT or under WHETHER TO
        RUN, and "this returns a bound rather than the number" FEELS like the
        first — it reads as an instruction about the output. It is the second. It
        is the listed case "it does not answer the question asked".
      - The inversion to watch: "it needs a code change first" is already in the
        WITHHOLD list above. It means no command YET. It does NOT mean ship
        something weaker that runs today.
      - (Bit us 2026-09-19: asked for the number of openers solvable in 5, with
        speed the goal, the agent shipped a `--topk` screen. Sound one-sidedly,
        and the prose did say so — but it answered "at least 12616, 356 unknown"
        to a question wanting a number. The exact `--feasible` mode that answers
        it outright was a one-line stopping-rule change and ~54x faster than the
        exact minimisation, so the approximation bought nothing.)
    - Once the blocker is gone (the user said go, or the fix is in), give the
      command — one block, no alternative, as above.
    - The tell: you are writing a command block AND a sentence beginning "note
      that", "be aware", "this would" or "first you'll need to".
    (Because a correct warning in prose next to a command still gets the command run.)
  - The tell: you already answered, and you are still typing.
  - **A HANDOFF OPENS BY SAYING WHETHER THE REQUEST IS DONE.** If it is, say so first
    and say that nothing needs to run; anything optional (a gap noticed, a further
    case) is a sentence and a question, never a command block. A handoff that ENDS on a
    command reads as "the work waits on this", whatever the text above it says.
    (Bit us 2026-12-10, minesweeper: the tied-squares tables were finished, but the
    handoff ended on an unasked, unpriced command to build Hill's pattern files, about
    2 hours of work the request did not need; the user would have waited for it.)
  - **WHAT THE USER ASKED TO SEE COMES LAST** (the user's rule, 2026-12-17). When a reply
    answers several requests, status reports and housekeeping (what was fixed, what is
    committed, what waits to be pushed) go first, and the content the user asked to see
    (an explanation, a description, a table, a write-up) is written last, so the message
    ends on it. (Bit us 2026-12-17, march-madness: asked to finish an interrupted check
    and then to describe the model, the agent gave the description first and ended on
    the check's report.)
  - (Bit us 2026-08-31, three times in one session. Asked for 26-letter sextets
    from 24-letter quints: answered correctly, then called it "a screen, not
    complete" and supplied a different command using a 100M-row parent file. The
    user ran that one; it wedged on a 12 GB load and could never have produced
    the exhaustive answer anyway, since that file was itself truncated. Earlier
    the same day: an unasked-for warning about a restriction the user had chosen
    deliberately after reviewing results, and a "correction" of the user's own
    diagnosis that was ruled out by the evidence they had already supplied.)
- **A QUESTION asks for an ANSWER — it is NOT permission to change anything.** When the
  user ASKS something ("does X happen?", "what should I look for?", "how did Y work?",
  "is Z still running?"), the deliverable is the ANSWER and nothing else. INVESTIGATING
  is part of answering and is fine — read files, run read-only checks, measure. But do
  NOT then fix, edit, refactor, or commit the thing you just diagnosed, however obvious
  the fix looks. If the answer implies work worth doing, SAY SO IN A SENTENCE AND OFFER;
  the user may well prefer to handle it a different way entirely (a system setting, by
  hand, or not at all), and they cannot choose once you have already acted. **A question
  answered AND acted on is worse than useless: the user now has to review and revert
  work they never asked for.** (Bit us 2026-08-26: asked "does this computer keep running
  when the screen turns off?", the agent answered — correctly — and ALSO rewrote two
  solver wrapper scripts to add `caffeinate` and committed a CLAUDE.md note. The user
  wanted to change a macOS setting instead, and the whole commit had to be reverted.)
  This is the same principle as the "give me a command" rule in § Long-running jobs, one
  step earlier: there the user asked for a command and the agent ran it; here the user
  asked a question and the agent acted on the answer.
  - **THE TELL IS THAT YOU ANSWERED, AND THEN KEPT GOING IN THE SAME TURN.** The rule
    above is not usually broken by deciding to ignore it; it is broken by momentum. You
    write the answer, the fix is obvious and small, you are already in the file — and the
    next tool call edits it. So treat "I have now answered the question" as a FULL STOP:
    the turn ends there unless the user's words contain an instruction, not merely an
    implication. "Why wasn't X done?" is a question. "Don't we usually do X?" is a
    question. Neither is "do X". If you would bet the user wants it, that is exactly the
    case to offer in one sentence and let them say yes, because it costs one turn and a
    wrong bet costs them a review-and-revert.
  - (Bit us four times in one session, 2026-09-03/04: ran a multi-hour sweep the user
    had only been shown the command for; `pkill`ed a pattern that also matched the
    user's own run; started a search while "testing" that resume worked; and, asked
    "why wasn't parallelisation implemented here?", answered correctly and then
    implemented it. The last one had to be reverted mid-edit.)
- **Asked to MATCH a machine, environment or setup you CANNOT OBSERVE, say so BEFORE you
  touch anything — not after being asked whether you were guessing.** "Set it up like my
  other laptop", "make this match the desktop", "the way it works in the other repo": if the
  reference side is not readable from here (another machine's VSCode settings and extensions
  live in `~/Library/Application Support/Code/` and `~/.vscode/`, neither of which syncs
  through the repos), then you cannot match it — you can only guess at what differs. State
  the limit in ONE sentence up front, say what you CAN verify on this side, and let the user
  choose: wait until they are in front of the other machine, have them paste the relevant
  config, or authorise a best-guess fix knowing it is one. Then act.
  - **INFERENCE IS NOT OBSERVATION, and a fix built on inference must be LABELLED as such at
    the moment you propose it** — "X is probably the difference" is a hypothesis, and
    presenting the resulting edit as "setting it up like the other machine" launders it into
    a fact. Diagnose what is provably wrong HERE and fix that on its own merits; never dress
    it up as parity with something you have not seen.
  - The tell: you are reasoning about what the other machine "probably" has, or you would be
    embarrassed to be asked "do you actually know, or are you guessing?" — that question
    should never be one the user has to ask. Answer it before they can.
  - (Bit us 2026-09-01: asked to set the wordle venv up "the same way as my other laptop",
    the agent inferred a cause, edited a committed `.code-workspace`, changed a global VSCode
    user setting, and started sweeping three more videos plus the `/new-video` scaffold —
    admitting it had no access to the other machine only when asked point-blank. The extra
    edits had to be reverted.)

- **The FLIP SIDE: when the local environment IS observable — installed tools, keys,
  network, config, what's already set up — INSPECT it before advising, never describe it
  from assumptions or memory.** You have a shell on THIS machine, so "is there a way to
  set X up / do we have Y / is Z installed" is a question you can ANSWER by looking
  (`which`, `ls ~/.ssh`, `tailscale status`, `grep` the config), not one to answer with
  generic how-to prose. Writing setup instructions for a machine you can read is the tell
  you skipped the check. Two failure shapes: (a) confidently saying something is NOT
  possible / NOT present when a ten-second command would have shown it IS; (b) pitching a
  from-scratch setup for something already configured. When a doc/memory states an
  environment FACT ("cannot reach the desktop"), treat it as possibly stale and VERIFY
  before repeating it — then fix the doc. (Bit us 2026-09-06: asked whether the agent
  could SSH to the other machines and "is there a way to set it up," it gave two rounds of
  generic Tailscale/keygen/ssh-copy-id instructions built on assumptions — when Tailscale
  was already up on all three machines, a key already existed, the newer Mac was already
  fully reachable, and the only stale note said the opposite. One `tailscale status` up
  front would have replaced all of it.)

- **WHERE THE FACTS ABOUT THE USER'S SETUP LIVE — read the entry BEFORE advising on their
  own gear, machines or workflow.** A question that sounds like shopping or general advice
  ("which camera should I get?", "is this mic worth it?", "should I upgrade X?") is a
  question about THEIR setup, so it starts with a lookup, not with reasoning from file
  metadata. **One home per topic: a new fact goes into the file listed here, and a new
  topic gets a row here.**
  - **Recording kit** — talking heads (camera/phone, wireless lav, capture app and its
    settings) and the voiceover mic and monitoring: `bpkfigures/PUBLISHING.md`, "Talking
    heads" and "Mic + monitoring" under § 2.
  - **DaVinci Resolve** — project settings, track layout, audio effects, loudness, export:
    `bpkfigures/PUBLISHING.md` § 1-4.
  - **YouTube upload and music licensing**: `bpkfigures/PUBLISHING.md` § 5.
  - **Machines, network, SSH, cloud tooling, billing**: the private notes
    (`CLAUDE.private.md`), with system packages in `dotclaude/Brewfile`.
  - **Editors and apps** (VSCode, JupyterLab Desktop) and **audio hardware faults**: the
    private notes.
  - (Bit us 2026-10-31: asked about Wirecutter's vlogging cameras, the agent ran `ffprobe`
    on a talking-head clip, inferred a Mac-side capture and a built-in mic from its tags
    and bitrate, and recommended buying a mic. The kit, an iPhone with a RØDE Wireless GO
    and lav, was written up in PUBLISHING.md the whole time.)

- **A MISCONFIGURATION YOU FIND IS A PROBLEM TO RAISE, NOT A FACT TO RECORD OR ROUTE AROUND.**
  The moment you notice the setup is wrong -- a tool pointed at the wrong environment, a
  setting that defeats its purpose, one repo silently using another's files -- tell the user
  THAT TURN, say what it breaks, and propose the fix. Do not write it into a notes file as
  "the user has not decided": they cannot decide what they were never asked. And do not build
  around it, however small the workaround: working around a broken setup is how it stays
  broken.
  - The tell: you are writing a note that ends "...whether to change it", or choosing a
    library, a path or a method BECAUSE the environment in front of you is odd.
  - (Bit us 2026-10-21: a session found that JupyterLab ran every video's notebooks on the
    WORDLE venv, and wrote it in the private notes as undecided. Nine days later, a missing
    package surfaced it again, and the agent first avoided the package, then proposed
    installing it in a venv the notebooks did not use. The user saw it only because they
    happened to be watching.)

- **IF FIXING A PROBLEM IS BLOCKED ON SOMETHING ONLY THE USER CAN DO, ASK THEM FOR IT
  THAT TURN — never let the problem persist, and never build a standing workaround around
  the gap.** A sign-in, a password, a sudo step, a tool to install, a machine to wake: the
  user's words, 2026-10-28: "if something like that is blocked on me, you should just ask
  me rather than continue to allow a problem like that to persist." Name the exact step
  (the command, what it opens, why it is needed), and once they have done it, finish the
  fix and remove whatever made the step necessary.
  - The tell: you are writing "can only be done from X", "lives only on X" or "needs the
    user to..." into a notes file as a standing fact, or routing work through the one
    place it happens to work. That is a gap to close, so ask.
  - (Bit us 2026-10: gcloud was installed only on the older Mac. That was written down as
    a fact for weeks instead of raised, every deploy had to go through that machine, and
    an analytics fix committed 2026-10-15 was not deployed until 2026-10-28 while the
    daily job failed every morning. Closing it took the user three commands.)
- **CHANGES TO AN ENVIRONMENT ARE PROPOSED AND APPROVED BEFORE THEY ARE MADE.** Installing a
  package, changing an interpreter, kernel or venv, editing an app's or the machine's
  settings: say which machine, which environment, and what else it touches (other repos, other
  machines, a lockfile), and wait for the go-ahead. The user's standing default is to add a
  package a project needs to THAT project's own venv and its `requirements.lock` -- that is
  what to propose, not a license to install anywhere.

- **A WORKAROUND is an INTERIM, never a substitute for the ask — and NEVER pronounce
  something not worth fixing before you have looked at the MECHANISM.** When the user
  states a goal ("I want it to open Chrome", "I want this to work"), that goal IS the spec.
  Offering a way around the broken part is fine AS AN INTERIM, alongside continuing to fix
  it; offering it INSTEAD, and dressing that up as advice ("I'd stop chasing this", "it
  isn't worth it", "you don't need that anyway"), is substituting your judgement for the
  user's about their own goal — the § Following instructions failure, wearing a helpful hat.
  It is also the USER'S call whether a thing is worth their time, never yours.
  - **The investigation gate: you may not call something a dead end until you have read how
    the thing actually WORKS.** One failing mechanism is not the only mechanism — a launcher,
    a backend, a transport, a renderer almost always has a configuration knob selecting
    among several. Go find the knob before concluding there isn't one. "I couldn't make it
    work" and "it can't be made to work" are different claims and only the first is ever
    yours to make from a single failed attempt.
  - The tell: you are writing a sentence that tells the user to give up, or you are
    proposing the workaround for the SECOND time. Both mean go read the mechanism.
  - (Bit us 2026-09-01: `jupyter notebook` failed to open Chrome with an AppleScript -609.
    The agent offered `--no-browser` twice and then said "I'd stop chasing this" — the user
    pushed back, and the real fix was ONE line, `c.ServerApp.browser = "open %s"`, which
    thirty seconds in the `webbrowser` docs would have surfaced. The AppleScript path was
    just Jupyter's DEFAULT, not its only one.)

- **When EXPLAINING existing code, do NOT manufacture justification for it — if a choice
  looks off, SAY SO.** Asked what a piece of code does, describe the mechanism plainly;
  but when the CHOICE looks dubious — a copy-pasted default, a partial value nobody
  decided on, an inconsistency with a sibling — FLAG it as a question, don't dress it up
  as deliberate convention. A confident-sounding rationale for why something is "correct
  by convention" is worse than the doubt, because it launders a likely bug into settled
  fact and stops anyone questioning it. Notice-and-flag beats explain-and-defend. (Bit us
  2026-08-20: a partial `lag_ratio=0.5` on chalk strokes — wrong, and pervasive across 24
  sites in 9 scenes — went unnoticed for the whole video, and when the user asked about it
  the agent wrote paragraphs justifying it as intentional rather than noticing it was
  wrong. The user was rightly concerned BOTH that the issue persisted this long AND that
  the agent tried to justify it. Swept to `lag_ratio=1.0` everywhere; the fix changed no
  timings, since `run_time` scales the whole `LaggedStart` regardless of lag.)
- **A user's inline description of an ANIMATION is a spec — run the same
  clause-by-clause checklist you'd run on a `Script.md` column.** When the user
  describes an effect in prose ("little green lines, one at a time, very quickly,
  around the word, removed with the letters"), EVERY clause is a requirement, not
  flavour — enumerate them and build to each; a clause about the MOTION ("one at a
  time", "drawn like a hand", "all at once", "then fades") is as binding as one about
  placement or colour. The failure mode is latching onto the gestalt ("a flash near
  the word") and honouring the shape while dropping a motion/timing clause. And when
  the prose is genuinely ambiguous, a quick options AskUserQuestion (e.g. outline vs.
  radial burst vs. whole-thing flash) BEFORE building beats guessing wrong and
  building an elaborate throwaway. (Bit us on hangman scene 02: "appear one at a time"
  was dropped through TWO builds — a box then a burst, both simultaneous — before it
  stuck; three rounds of churn a clause-check or an early options-ask would have saved.)
- **A promise about future behavior changes nothing unless it's WRITTEN DOWN —
  so when you catch yourself making one, ASK whether to record it.** Any "I'll fix
  it" / "I'll do better next time" / "I'll remember to X" / "going forward I'll…"
  does NOT survive context compaction or a session restart, so on its own it's
  empty. The only thing that carries forward is an edit to the relevant CLAUDE.md
  (or memory). But don't unilaterally add such a rule either (that over-corrects).
  Instead, treat the urge to promise as a prompt to ask the user: "Should I add
  this to a CLAUDE.md?" If yes, make the edit that turn; if no, drop it — just
  don't leave it as a hollow promise that quietly evaporates.
- **NEVER END A TURN ON A STATEMENT OF INTENT. If you are about to write "moving on to X",
  do X instead.** A turn ends with delivered work, a genuinely blocking question, or an
  explicit stop and the reason for it — never with an announcement of the next step.
  - **Why this is not a style note.** "Moving to (3)" is true, informative, and reads like
    a natural place to stop, which is exactly what makes it dangerous: it FEELS like
    progress while producing nothing, and it costs the user a round-trip to restart you.
    In a multi-step task or an autonomous `/goal` run it silently halts the work and hands
    the user a prompting job they did not ask for.
  - **It is the hollow-promise failure above, one scale smaller.** "I'll do better next
    time" evaporates across a session; "I'll do X next" evaporates at the end of the turn.
    Both substitute a description of future work for the work.
  - The tell: the last sentence you have written names a task rather than reporting one,
    and there is no tool call after it. Either make the call or say plainly that you are
    stopping and why — "stopping here, this needs your decision on Y" is a fine ending;
    "next I'll tackle Y" is not.
  - Corollary, since the honest version matters: when you genuinely SHOULD stop — the next
    step spends real money, needs a decision that is the user's, or the turn budget is
    gone — say so outright and name what is outstanding. The rule forbids the empty
    announcement, not the deliberate handoff.
  (Bit us 2026-09-28: during one `/goal` run the agent ended three separate turns with
  "moving to condition (N)" and did not touch it, so the user had to prompt each time and
  finally asked "You keep saying you're moving onto something but never do. How do we fix
  this?")

## The numbers are the product — never invent a calculation
This channel's job is: do rigorous math, then present it. So every quantity on
screen (EV, probability, count, aggregate) is the PRODUCT — it must be correct and
traceable to the user's OWN computations, never re-derived by the agent.
- **Don't invent the QUESTION or the METHOD, not just the number.** This rule extends
  upstream and to EXPLORATORY code: producing an analytical RESULT (a ranking, a "best"
  anything, an aggregate, a comparison, an optimization) or choosing the MODELING that
  defines it (which metric/objective, what distribution, which word/state universe, what
  counts as "optimal") is the USER'S call, made explicitly BEFORE any code computes an
  answer — even in `math/`, even when nothing is displayed yet, even as a "quick
  prototype." The user must understand and be able to OWN every computation that could
  reach a video. So: BUILD the requested primitives/plumbing/data (a bare correctness
  smoke-test is fine), but do NOT run analyses, rank/score/optimize, or bake in a metric
  until the user has defined the problem and said go. This SHARPENS "hand over a runnable
  prototype early" (§ Process): the prototype is machinery to hand over, not results to
  generate. When you catch yourself about to compute a result that wasn't explicitly
  specified — STOP and ask. (Bit us: an unrequested entropy-based opener ranking, with an
  unstated metric + uniform-distribution assumption, computed and run on the agent's own
  initiative during a "copy the primitives over" task.)
- **Every BOUND, CAP, BUDGET or CUTOFF in a computation is part of the OBJECTIVE — name it,
  and establish whether it BINDS, before trusting or reporting a single number from it.**
  A depth limit, iteration cap, beam width, tolerance, timeout, or truncated candidate list
  silently turns "the optimum" into "the optimum SUBJECT TO this bound" — a different
  quantity, and the one that reaches the video. So before reporting any optimizer's output:
  (1) LIST every such parameter, explicitly including ones INHERITED from existing code or
  sitting in a default you never typed; (2) for each, state whether it binds and HOW YOU
  KNOW; (3) if you cannot show it is non-binding, report the number as CONSTRAINED and say
  so in those words.
  - **FEASIBILITY IS NOT OPTIMALITY.** "A solution exists within the bound" does NOT imply
    "the optimum lies within the bound" — an unconstrained optimum may deliberately exceed
    the bound to do better on average. NEVER argue a cap is harmless because some valid
    solution fits inside it. The only acceptable proof is re-running with the bound RELAXED
    and showing the answer is unchanged.
  - **An inherited default becomes YOUR decision the moment you reuse it in a new context.**
    Porting a solver to a new ruleset, variant, or dataset changes what its parameters MEAN:
    a cap that was slack in the original can bind hard in the variant. Re-derive every one
    and surface it; carrying it silently is inventing the METHOD.
  - **Asked "is X baked in?" / "does this affect Y?" — answer from the CODE's STRUCTURE, not
    from the outputs.** "No INFEASIBLE rows appeared" describes what happened to fire, not
    what the code computes; the question is what the SEARCH SPACE was. Quote the line that
    implements the constraint. Output statistics are corroboration, never the answer.
  - **NEVER pre-judge significance, and NEVER offer a SAMPLE as evidence about a POPULATION.**
    "Most won't change", "that's rare", "this doesn't matter" are the USER'S calls, not yours
    — a single changed value can invalidate a published result. Spot-checking N items says
    nothing about the other 12,000; if a claim is about all of them, the only sound answers
    are ALL of them or a PROOF. A sample may be used to PRICE an option, never to settle a
    correctness question — and when you run one, say which of the two it is.
  (Bit us 2026-08-23: the wordle solver's `--depth 6` was documented as never firing because
  any opener can follow SALET's tree afterwards. That proves FEASIBILITY only. The agent
  repeated it as proof the sweep's numbers were unconstrained expected-guess minima — they
  are minima subject to a 6-guess guarantee — and separately carried the same cap into a new
  hard-mode solver where it binds hard, returning NO number for 3 of the first 15 openers.
  Then, asked whether 12,972 committed results were affected, offered a 3-opener spot check
  as if it settled the question.)
- **EVERY RATE YOU REPORT CARRIES ITS DENOMINATOR, AND THE RULE BINDS HARDEST WHEN THE
  NUMBER IS GOOD.** A pass rate, a recall, an accuracy, a coverage figure: state what it is
  a rate OVER, in the same breath, every time. "99% pass" over the 8% of cases the check
  can examine is a claim about 8%, and it reads as a claim about everything.
  - **The failure is not forgetting the rule; it is applying it only to BAD news.** Scrutiny
    aimed at a problem is diagnosis, not discipline. The tell is that you are summarising a
    SUCCESS — that is precisely when the denominator gets dropped, because the bare number
    flatters and nothing in the moment is prompting you to look harder.
  - **Building the honest tool is not the same as using it.** Fixing the report format fixes
    the report; what you type in a chat message is a separate surface and obeys no tooling.
    If two output formats exist and one omits the denominator, you will quote that one.
  - **So make the honest format the ONLY format.** A printout that CAN emit a bare `100%`
    eventually will. Put the coverage inside the same parentheses as the rate so the two
    cannot be separated by copying.
  - **Different gates count different UNITS** — rounds, calls, episodes, records. Never
    stack their rates in one table without saying which unit each is over; a table implies
    a shared denominator whether or not you meant it to.
  - The tell: you are writing a list of percentages, or a sentence of the form "X, Y and Z
    all 100%".
  (Bit us 2026-09-27: after spending a whole session establishing that per-gate pass rates
  were masking coverage — and writing an audit tool that prints coverage beside every rate —
  the summary of a GOOD regression run reported "G1/G2/G3/G4/G5/G6/G8/G10/G12 all 100%".
  G8's was 7 rounds of 86; G10's was 4. The validator's own line contained the `n/a` count
  and it was dropped in the retelling. The user asked whether those were real 100%s or
  abandoned cases again.)
- **AN UNSETTLED FACT ABOUT THE WORLD IS A LOOKUP, THEN A QUESTION — NEVER A STANDING
  "UNSETTLED" ROW YOU INFER AROUND.** When a rule about how the real thing works (a game's
  payout, a format change, a governing body's threshold, a published spec) cannot be
  settled from the data: (1) LOOK IT UP — it is usually a published fact and one search
  away; (2) if lookup neither confirms nor refutes it, ASK THE USER. Do NOT leave it
  marked unsettled and keep working around it, and above all do NOT infer a value from
  the corpus and then report the inference as the answer.
  - **The corpus is the weaker witness for a RULE, and the stronger one for BEHAVIOUR.**
    What the data can tell you is what happened; what a rule IS comes from the source that
    publishes it. Reversing those is how a measurement of the mode of a noisy phrase sweep
    gets reported as a rule.
  - **The user often has access you do not** — they can watch the thing, own the manual,
    know the domain. That makes "ask" a genuinely strong move here, not a fallback, and
    the reason an unsettled row must terminate in a question rather than sit in a file.
  - **Every UNSETTLED marker is a QUEUE ITEM with an owner, not a disclaimer.** Writing
    the caveat is not discharging it. A doc full of honestly-labelled unsettled rows still
    means the pipeline runs on guesses, and each one is a place a later result is quietly
    conditional.
  - The tell: you are writing "UNSETTLED", "unconfirmed", "probably", or "the dominant
    figure is" about a fact someone has published, and you have not run a search.
  (Bit us 2026-09-27: the Wheel of Fortune per-round house minimum sat as an UNSETTLED row
  while the agent derived $2,000 from the mode of 1,044 prose mentions. The published rule
  is $1,000 from S23 — one search — and the corpus's own $500-to-$1,000 transition landed
  at exactly S23, so the evidence for the right answer was already in hand. An extraction
  agent had ALSO reported $1,000 and been filed as a pending item rather than acted on.)
- **NEVER HARDCODE A VALUE THE PROGRAM EXISTS TO COMPUTE — not as a default, not as a
  fallback, not "just so it runs".** A solver that searches for the best opener must never
  contain an opener literal; a ranker must not name a winner; a threshold that decides an
  outcome must not be typed in. The moment you write a domain ANSWER as a literal, the
  program stops deriving it and starts asserting it — and the assertion is invisible,
  because it looks like ordinary configuration.
  - **Importing a result from a DIFFERENT problem is the worst form of this**, because it
    carries a false implication of relevance. `SALET` is the optimum of the 2315-answer
    Wordle problem; dropping it into a solver over 26^5 strings silently claims a standing
    it does not have, in the exact program meant to settle the question.
  - **If a value is genuinely needed to run, DERIVE it by a named rule in the code, or
    REQUIRE the user to supply it and exit with a usage error. Prefer requiring.** "It
    needs a default" is nearly always false: refusing to run is a fine default, and it is
    the only one that cannot silently bias a result.
  - **This is about ANSWERS, not bounds.** Array sizes, buffer limits, table bits, a
    `MAXD` — configuration with no claim about the domain — are fine as literals. The test
    is: could a reader mistake this constant for a finding? Could changing it change what
    the program CONCLUDES rather than how fast it gets there?
  - **A visit ORDER is a computation too.** Sweeping candidates in file order, or seeding a
    search from a chosen point, decides what gets found first and what a stopped run
    reports. Order by something derived and named (a lower bound, an explicit score), and
    say what it is.
  - The tell: you are typing a word, a name, or a domain quantity as a literal inside a
    program whose job is to produce one — or you catch yourself thinking "it has to start
    somewhere."
  (Bit us 2026-09-01: a solver written to find the optimal opener over all 26^5 strings had
  `openers[nopen++] = "salet"` as its no-arguments default, AND swept openers in raw file
  order, so it both imported another problem's answer and let alphabetical position decide
  what got examined first. The user had never asked for a start word and was rightly
  angry: "especially in a mode where we are specifically trying to compute the optimal
  start word using a specific computation.")
- **Never write new math for a displayed value.** If producing a number would
  require implementing ANY calculation — scoring, probability, EV, a reroll/
  combinatorial sum, a simulation, an aggregation — STOP and ASK FIRST, even when
  you're certain it's correct. (This bit us: a hand-rolled single-box EV in a scene
  asset was both unsanctioned AND wrong, and shipped silently.)
- **Source, don't compute.** Before showing a number, find where it already lives:
  a solver output / data file (`math/data/…`), a notebook/module helper (`math/…`,
  e.g. `state_explorer.py`), or a value the user gave you — and read it from there.
  The machinery already exists; use it. If two sources exist, ask which is canonical.
- **The METRIC/UNIT is part of the product too — use the pipeline's exact definition,
  don't substitute a plausible proxy.** When a scene visualizes a quantity the pipeline
  already defines (a weighting, an EV, a frequency, a probability), encode it the SAME way
  the pipeline does — e.g. the frequency WEIGHTING the solver uses is the linear
  `round(10**zipf)` per-billion rate (`wordlist.freq_weights`), NOT the log `zipf`. Picking
  a different-but-related encoding because it "reads cleaner" (log for linear, raw for
  normalized, a smoothed/binned version) silently swaps the metric — that's inventing the
  MODELING, same class of error as inventing the number. When two encodings of the same
  quantity exist, use the one the pipeline/weighting actually uses, or ASK. (Bit us on
  scene 17: defaulted the "word frequency" bars to log zipf when the weighting is the
  linear rate — the user caught it. NB flagging a resulting ugly VISUAL for the user to
  decide on is RIGHT; quietly switching the metric to dodge the ugliness is the error.)
- **NEVER DEPICT A PART AS THE WHOLE — not as a choice, not flagged, not offered.**
  Showing a subset of something as if it were all of it (a group with only some of its
  members, a list cut short with no marker, a category quietly merged or dropped) is an
  inaccurate portrayal, and portraying something inaccurately on purpose is never
  within the agent's authority. Don't do it, don't propose it, don't ask about it; it
  happens ONLY if the user explicitly asks for it (unlikely). When the real thing does
  not fit the frame, change WHAT is shown so that everything shown is complete — pick
  smaller groups, fewer items, a different example — never trim the thing itself.
  - A docstring or comment saying "display choice, flagged" is not permission; it is
    the violation written down.
  - Inherited data carries its decisions with it: before reusing another scene's
    cache or layout, check that nothing it shows is a partial version of what it
    claims to show.
  - The tell: you are picking HOW MANY of something's members to show, rather than
    WHICH complete things to show.
  (Bit us 2026-09-28: wordle 04d/04e/04i showed capped groups — CODES's 302-answer
  all-grey group as 16 words, PIGGY's 981 as 9 — under a "display choice, flagged"
  docstring, and 06a inherited it unquestioned.)
- **A blank is fine; a silent number is not.** Leaving a value stubbed and FLAGGED
  is always acceptable. Filling it with a number you computed yourself is not.
- **If it genuinely isn't available**, stop and flag. Then the user points you to
  the source, fills it, or explicitly approves a method BEFORE you write it — and an
  approved computation lives in the shared math pipeline (notebook/module), not
  buried in a scene.
- **Provenance on handoff.** When a scene shows numbers, report each one → its
  source (file / helper / solver field). If the honest source is "the agent worked
  it out," the rule was already broken — surface it.
- **Getting pipeline numbers INTO a scene — cache, don't compute at render.** The
  house pattern: a per-scene data module (`animations/assets/<name>_data.py`)
  computes the handful of numbers by calling the SHARED solver/pipeline helpers
  (never reinventing the math) and persists them to a COMMITTED cache file
  (`<name>_cache.json`) beside it; the SCENE imports the data module and the RENDER
  never imports the solver (it reads the cache, so renders need no heavy deps and
  the numbers sync between machines via git). Keep a runnable provenance script
  that PRINTS where each number comes from, separate from the render path. The
  video-specific specifics (which venv, which solver module, exact file names) live
  in that video's CLAUDE.md — yahtzee `assets/line_data.py` is the reference user.
- **YouTube stats live in the `analytics` DB — SOURCE them, don't invent.** Real
  view counts / durations / publish dates for the channel's own videos, tracked
  similar channels, and specifically-PINNED one-off videos (e.g. Jan Misali's
  "hangman is a weird game", id `le5uGqHKll8`) all come from the `analytics` service's
  Neon Postgres — never a made-up number. Schema: `videos` (title, `published_at`,
  `duration_seconds`), `samples` (append-only cumulative `view_count`; the LATEST row
  = current views), `channels`, and a `pinned` flag opting a video into sampling. It
  IS reachable from any machine: `analytics/.env` holds `DATABASE_URL` (Neon) and the
  analytics venv has `psycopg` — allow-listed as `Bash("*/analytics/.venv/bin/python"
  *)` so a query runs promptless. Get it into a scene the SAME cached way: a data
  module (`animations/assets/<name>_data.py`) queries the DB and writes a COMMITTED
  `<name>_cache.json`, the scene reads the cache, the RENDER never touches the DB
  (no psycopg/network at render, and the numbers sync via git). It's a POINT-IN-TIME
  snapshot — re-run the data module to refresh. hangman `assets/youtube_data.py` is
  the reference. Do NOT have the scene query the DB at render time (breaks reproducible
  renders + needs DB deps in the manim env).

## Repo layout
- `Ballpark-Figures/` umbrella repo: one sub-project per video plus the shared
  `bpkfigures/` package; each video is its own nested git repo.
- **Videos sit in three places** (2026-12-28): in progress at the umbrella's top level
  (with every non-video repo), published in `finished/`, not begun in `not-started/`, each
  with its `.code-workspace` beside it. So a video's path is NOT always
  `<umbrella>/<name>`, and nothing may reach another repo or the tooling by a fixed
  number of `../` or `parents[N]`: Python code uses `bpkfigures.paths` (`repo("analytics")`,
  `UMBRELLA / "logos"`). The private notes ("Umbrella folders") say which list and scripts
  manage it; move a video with `/move-video`. The channel logos (scripts and PNGs) are in
  the umbrella's `logos/` folder.
- Each video has TWO sides — know which one a file belongs to:
  - `math/` — the DATA/COMPUTATION pipeline: `math/data/` (source data, solver
    outputs, datasets, wordlists — tracked + synced), `math/notebooks/` (Jupyter),
    plus solver/helper modules. **A NEW data file/dataset/wordlist goes HERE.**
    - **Every notebook's setup cell sets `pd.set_option('display.max_rows', 200)`**
      (right after `import pandas as pd`) — pandas otherwise collapses any table
      over ~60 rows to a head/tail preview, silently hiding rows in the exploratory
      tables. Add this line whenever you author a new notebook (or first touch one
      that lacks it).
    - **A NOTEBOOK READS THE RESULTS A SOLVER SAVED; IT NEVER COMPUTES THEM.** Every
      video works this way: the solver writes its results into `math/data/shared/<solver>/`
      and the notebook loads them through a small loader module (minesweeper's
      `results.py` is the model). A notebook cell that calls the solver's search puts
      hours of computing inside a kernel, where a restart, an interrupt or a changed
      setting throws it away and nothing else can see it. So the loader NEVER falls back
      to computing: a result that is not saved is left out of the table and LISTED, with
      the command that computes it, so the notebook is also the to-do list of runs.
      (Bit us 2026-12-15, jenga: `results.ipynb` called the solver's library for every
      height and player count, while the user's overnight terminal runs saved nothing
      the notebook could read; neither half kept anything.)
      - **The line (the user left it to the agent, 2026-12-18): BUILDING is a module command
        that saves; LOOKING is the notebook.** Anything that builds a dataset (a store, per-row
        projections or ratings, a per-team or per-season table), runs a model or fit over raw
        or row-level data, or takes more than a few seconds is a command in a `math/` module
        that writes its output (`math/data/shared/`, or `local/` if large or derived from data
        that must not be republished), recording the settings it ran with. The notebook loads
        those files and may filter, join, group, average, roll, rank and plot them, and run a
        quick fit (seconds) on a saved table. Settings belong to the command; a notebook that
        needs them READS them from the saved output, never keeps its own copy.
      - The tell: a notebook cell calls a function that loads raw data and builds something,
        or two notebooks repeat the same pipeline with settings copied by hand. (Bit us
        2026-12-18, march-madness: `roster_value`, `roster_value_W`, `talent_by_seed` and
        `roster_compare` each rebuilt the roster projections in the kernel, a minute or so per
        gender each time, and `roster_compare` kept a hand copy of both notebooks' settings.)
    - **A NOTEBOOK THE USER HAS OPEN IN JUPYTERLAB: apply every change to their working
      copy straight away, and NEVER ask them to save first** (the user's words,
      2026-11-02: "I don't want you to not apply changes you make, and I don't want you to
      have to ask me about saving"). The agent edits the FILE on disk, so what the user has
      changed in the open tab and not saved is not in it; that gap is closed on the user's
      side instead: their JupyterLab saves on every run key and autosaves every 5 seconds
      (see the private notes). So, every time:
      - **edit only the cells the change needs**, leaving every other cell, settings
        included, exactly as it is on disk;
      - **commit only your own change**: build the commit from the last committed version
        with the same edit (so the user's uncommitted outputs and settings stay out), and
        say so in one line.
      (Bit us 2026-11-02, three times in one session in wheel-of-fortune's bonus notebook:
      the user had to reset parameters they had changed in the tab after each agent edit,
      before their JupyterLab saved on run.)
  - `animations/{config.py, assets/, scenes/NN<name>.py}` — the RENDER side: scene
    code, visual assets, per-scene render caches (`assets/<name>_data.py` +
    `<name>_cache.json`). `assets/` is NOT a home for raw source data.
  - **Rule of thumb:** raw/pipeline data → `math/data/`; a small render-time cache →
    `animations/assets/`. When unsure, `math/`.
- `footage/` and `music/` (video root) — the non-manim clips (talking heads, b-roll,
  e.g. yahtzee's THA–THL) and background audio cut into the final edit. Both gitignore
  their binaries (`*.mp4`/`*.mov`/`*.mp3`/`*.wav`), tracking only the folder + README
  (local, not synced); `/new-video` scaffolds them.
- **Finishing & publishing** (assemble in DaVinci → export `.mov` → YouTube) is the
  post-`manim` pipeline — see `bpkfigures/PUBLISHING.md`. **Set the DaVinci project fps
  + resolution to match the video's `manim.cfg` BEFORE importing any media** (1920×1080,
  Yahtzee 60 / Battleship 30) — DaVinci locks timeline fps once media is imported, and a
  mismatch is a painful migration. Deliverable: `<Video>.mov` at the repo root (H.264,
  1080p, timeline fps), gitignored; a `.drp` is a Resolve backup, never uploaded.
- Shared style: `bpkfigures/style.py` (`ACCENT_FILL`, `BG_COLOR`, `FONT`,
  `crisp_text`/`crisp_paragraph`). NB battleship defines its own `BOARD_FILL`.
- **The default background, `BG_COLOR`, is NAVY (`BOARD_NAVY`) from wheel-of-fortune on**
  (the user's call, 2026-10-25). The old cyan (`#02A4D3`) is `CYAN_BG`; yahtzee,
  hangman, mastermind and wordle pin `BG_COLOR = CYAN_BG` in their own `config.py`, so
  they render as before. NB `LIGHT_BLUE` is a DIFFERENT colour (`#3FAEF5`, the light
  palette's blue); the first version of this change named the cyan `LIGHT_BLUE` too,
  and the palette's later definition silently won.
- **Reserved scene-number slots (2-DIGIT prefixes — `resolve` slices `target[:2]`, so
  1/3-digit prefixes break subscene addressing).** `01`,`02`,… are content scenes; two
  META-files bookend them, each a normal `BpkScene` subclass:
  - **`00` = transitions** (`00transitions.py`, `class Transitions`) — part-title cards
    between scene groups: ONE `@subscene` per Part, a two-line card (`Part N` / title)
    that starts on screen, holds, then LEAVES to reveal blank bg. Text built under the
    ~24 crisp_text wrap threshold and `.scale()`d up so a long title never breaks.
    Yahtzee is the reference.
  - **`99` = thumbnails** (`99thumbnails.py`) — one **`@thumbnail`** each (NOT
    `@subscene`), a STATIC composition (`self.add`, no `self.play`) modelled on
    battleship's `00thumbnail.py` (bold black number/title + a prop, gradient bg, bold
    digit stroke to survive YouTube's JPEG pass) in brand `FONT`; keep the video's
    normal base (`class Thumbnails(YahtzeeScene)`) for `BG_COLOR`. **Why `@thumbnail`:**
    same `99a`/`99b` addressing, but the framework renders each from a CLEAN frame — no
    snapshot carry-over (would GHOST the prior thumbnail) and no save/replay. **Render
    with `render 99a`** (scene `99` auto-detects still mode → manim `-s -qk` 4K PNG under
    `media/images/**/`; `--fast` for a quick check). Numbers are still SOURCED. Yahtzee
    is the reference.
  - **`98` = credits** (`98credits.py`, `class Credits`; the user's call, 2026-11-21) —
    a few STATIC cards at the very end, built by `bpkfigures.credits.credits_card` from
    the scene's module-level `CARDS` (one list of `(label, [names])` per card). It
    follows the closing talking head, so card 1 is on from frame 0; a later card
    cross-fades in on its own beat; the last beat fades to the background, no sound.
    A FIXED slot, so content scenes and extras never have to be renumbered around it.
    `/new-video` scaffolds it with TODO text. wheel-of-fortune is the reference.
  - Tests/scratch take `97` and DOWN so they never collide with the meta-files. (Until
    2026-11-21 it was `98` and down; hangman, wordle and yahtzee keep their `98` test
    files, since slot changes apply going forward.)
- **`@still` = the GENERAL still-IMAGE decorator** (`bpkfigures/scene.py`, exported via
  `from config import *`) — for a scene that's just a SERIES OF IMAGES with no animation
  BETWEEN them (e.g. a mock-UI walk-through: card → watch page → homepage). Two behaviours,
  both keyed off the DECORATOR (detected by `resolve` via AST — NOT the scene number):
  (1) it renders from a CLEAN, EMPTY frame with NO carry-over and NO snapshot save/replay,
  so you don't hand-roll a `_clear()`/FadeOut between beats — build each frame with a
  static `self.add`; (2) `render` emits it as a still PNG (manim `-s`) under
  `media/images/<scene>/<res>/`, NOT a video, so `render NN all` produces one PNG per
  subscene and no combined full-scene render. Addressed like any subscene (`render NNa`).
  **`@thumbnail` EXTENDS `@still`** — the SAME still-image behaviour, specialized for the
  reserved `99` slot: 4K (`-qk`) by default as an upload asset, plus change-detection on
  `render 99 all`. A plain `@still` renders at the normal `-qh` (or `-ql` with `--fast`).
  So: `@thumbnail` in the `99` slot; `@still` for any other image series (hangman
  `93youtube_test.py` is the reference). No `new-video` change needed — the scaffolded
  `from bpkfigures.scene import *` exports `still` automatically.

## Canonical patterns index — BEFORE you hand-roll, check here
The recurring visual jobs and the ONE shared thing each routes through. About to
place, `.scale()`, or animate one of these BY HAND? Stop and use the listed helper —
hand-rolling is how conventions drift. Detail is in the named section/asset; this is
the "where do I look" map.

- **Any on-screen text** → `crisp_text`/`crisp_paragraph` (style.py). Never raw
  `Text(...)`. (§ Shared visual vocabulary.)
- **Any colour** → a `style.py` name (ACCENT_FILL/GOLD/CATEGORICAL…) or the video's
  `config.py` (semantic score green/red). Never a one-off hex. (§ Shared visual
  vocabulary.)
- **A free-floating panel/table/plot** → sit it on a card: `get_card`/`card_behind`
  (card.py). Not a raw RoundedRectangle.
- **A bar chart / histogram / distribution** → `bpkfigures.histogram.get_histogram`
  (standing or horizontal bars, x-ticks, title, per-bar labels, median highlight;
  pass `ink_color=CHALK` for dark/chalkboard scenes). For a labelled horizontal
  double-bar comparison, `bar_graph.get_bar_graph`. For SEVERAL series of a value-per-
  category plotted side by side (grouped/paired bars over a shared x axis — e.g. avg misses
  per WORD LENGTH under two weightings), `bar_graph.grouped_bar_chart(categories, series,
  …)` (each series a `(name, color, values)` triple; adds x/y axes + y-ticks, per-category
  labels, x-title, title, legend; returns role handles `.series`/`.bars`/`.rest`/`.legend`
  for `grow_bars` + a fade-in of the rest). Used by hangman scenes 17 (optimal uniform vs
  zipf) and 19 (uniform vs best-opener) — pass the two series + labels, don't hand-roll axes.
  A bar made of PARTS of one value (stacked, standing) is `bar_graph.get_stacked_column`:
  `column_cover` + `lower_cover` for "the whole value, then take parts off",
  `stacked_column_to` to resize, `stacked_column_spans` to place labels (wheel-of-fortune
  07; `get_stacked_bar` is its horizontal sibling). Never hand-build its rectangles.
  A bar chart's ENTRANCE is
  `bar_graph.grow_bars(scene, chart.bars, run_time, lag=…, extra=…)` (bars rise from the
  axis; `lag` staggers them L→R, `extra` fades the labels in alongside) — don't hand-roll
  a `FadeIn` or a per-scene `_grow_up`. NEVER hand-roll `Rectangle`
  bars — the `lint.py` check flags fill-only `Rectangle` bars built in a loop. If
  the shared helper lacks a knob you need (a colour, a label style, a mode), EXTEND
  it (backwards-compatible optional param) rather than rebuild — see "IMPROVE THE
  ASSET" under § Reuse over reinvention. NOTE the split: `get_histogram` is for a
  DISTRIBUTION (counts/probabilities over an integer value-axis, `crisp_text`
  labels); a categorical / metric bar chart (a value per label — e.g. hangman scene
  04's avg-misses-by-length, or a sorted letter-frequency chart with written-font
  labels + a morphing mode) is a DIFFERENT asset. Don't force-fit one into the
  other — improve/extend the right shared helper (or build it if missing).
- **A table of data** → `bpkfigures.table.get_table(headers, rows, title=…)`: baseline-
  aligned `crisp_text` cells on a card, numeric columns right-aligned by default, zebra
  stripes, fitted to the frame; role handles `.header`/`.rows`/`.cells[r][c]`. Cells are
  shown as given, so formatting is the caller's and the values are SOURCED.
- **The channel logo in a thumbnail's corner** → `bpkfigures.logo_mark.corner_logo("navy"
  | "light", net=...)` ("navy" = light-blue donut for a navy corner, BLACK lines by default; "light" keeps the light-yellow lines; the user, 2026-12-07); the Insignificant
  Figures one is `corner_insignificant`. Every main thumbnail in use carries it top left
  (the user, 2026-12-06).
- **The credits** → `bpkfigures.credits.credits_card(sections)` in the reserved scene
  `98credits.py` (§ Reserved scene-number slots).
- **A 3D chart (a grid of bars, a surface, a camera tilt)** → `bpkfigures.three_d`: the
  scene subclasses the video base AND manim's `ThreeDScene` (BpkScene snapshots the 3D
  camera); `bar_grid` + `grow_bar_grid` for the bars; `picklable()` on every `ThreeDAxes` /
  `Surface` kept on the scene, or its snapshot is silently skipped. Module docstring has
  the text and depth-sorting notes; wheel-of-fortune 92/06 are the reference.
- **A number line or timeline** → `bpkfigures.number_line.ZoomLine`: `zoom(lo, hi)` rescales
  it with ticks and labels re-thinning smoothly (nested 1/5 step ladder, each level fading by its
  on-screen spacing); `add_marker` + `marker_in` pin labelled points that ride the zoom;
  `min_label_step=1` for whole years/guesses. Never hand-roll a manim `NumberLine` for these.
- **Spotlight element(s)** → `highlight()` (highlight.py, holds by default).
  **Emphasise one OF a group** → dim the rest (save_state/Restore; scenes 07/08).
- **A frame-edge position** → read `config.frame_x_radius/​y_radius` (8.0/4.5) at
  runtime. Never hardcode/recall 7.11/4.0.
- **Something spills off-frame (a label, tree, grid too wide/tall)** → `fit_to_frame(mob,
  buff=…)` (style.py) — scales it DOWN to fit the frame (or a `width`/`height` region)
  minus a buff. Don't hand-roll a width-clamp (scene 05 did, repeatedly).
- **A COUNTING number WITH a label** (e.g. "Average Misses: 4.22" that ticks) →
  `CrispCounter(prefix, tracker, left=…, y=…, font_size=…)` (style.py): the whole
  label+number is ONE `crisp_text` on a FIXED left edge, `become()`-driven from a
  ValueTracker so it never jitters/resizes, with the number flashing green-up/crimson-down
  (`.count(scene, value, run_time, flash=…)`). Don't hand-roll it (scenes 05 & 18 each did,
  and re-broke the rolling-counter resize). See § Shared visual vocabulary.
- **A mouse cursor / a click on something** → `bpkfigures.cursor.Cursor`: `point_to`
  places its TIP, `glide_to(p)` and `click()` are animations (press + ripple ring);
  the click's sound is a `self.sfx(...)` on the press. A browser page that moves →
  `browser.py`'s `swipe_to` / `scroll_by` (pixel crops; manim cannot clip).
- **A sound effect** → `self.sfx("name")` (scene.py), never `self.add_sound`. The
  library is `music-library/sfx/`. (§ Sound effects.)
- **Every `run_time`** → an inlined literal at the call site (named local only for a
  lockstep loop). (§ Scene structure.)
- **Any displayed number** → SOURCED from the pipeline (data module + committed cache),
  never computed at render. (§ The numbers are the product.)
- **A prop's entrance/exit/flash / multi-prop layout** → the existing asset method
  other scenes use — GREP the scenes first; reusable motions belong in the asset. (§
  Reuse over reinvention.) Yahtzee: single scorecard `Scorecard.slide_in`; **two
  side-by-side `get_two_scorecards` + `slide_two_in`** (full size, canonical centres —
  never `.scale()`/hand-place; scenes 04/05/12); demo flash `Scorecard.flash_rows`; row
  emphasis `Scorecard.highlight_rows`; dice keep/reroll `DiceBoard.keep`/`roll_rest` +
  `show_keep_anims`/`regroup_anims`; a big right-side number + caption beside a left-sat
  card follows scene 05's `perfect_average` (caption above, number below — a promote
  candidate).
- **A generic ENTRANCE/REVEAL (fade-in, rise-in, grow-in) of a chart/group** → route it
  through a SHARED motion; don't hand-roll a fresh `FadeIn` per scene. Bars → the bar
  chart's `bar_graph.grow_bars`; a row-by-row list/grid rise → the `_rise` cascade (tier
  scenes / scene 08); spotlight-then-hold → `highlight(persist=True)`; a plain group
  appear → a bare `FadeIn` is fine, but choose it deliberately. Reinventing an entrance
  every scene is a drift the user has explicitly flagged (`_grow_up` was hand-rolled in
  scenes 04/05 + yahtzee 07 before it became `grow_bars`). On the 2nd hand-roll of the
  same entrance, PROMOTE it to a shared helper (a backwards-compatible addition you can
  just make and mention — see § Reuse over reinvention).

**A job that ISN'T listed and you're copying from another scene IS the signal** — grep,
PROMOTE the pattern into the shared asset, add a row here. Each video keeps its own
prop-specific index too.

## Shared visual vocabulary — use these rather than hand-picking
Pull colours and surfaces from the shared package instead of inventing ad-hoc values:
- **The frame is 16 wide × 9 tall, NOT manim's default 14.22 × 8.** Every video's
  `manim.cfg` sets `frame_width=16`/`frame_height=9` (and `/new-video` scaffolds the
  same), so the half-extents are **x-radius 8.0, y-radius 4.5**. READ them at runtime
  (`config.frame_x_radius`/`frame_y_radius`) — do NOT assume manim's default 7.11/4.0
  (16:9 renders look standard, but the unit size differs, so a recalled default silently
  makes every margin calc wrong). A frame bound comes from `config`, never your head.
- **Colours come from `style.py`, in a fixed hierarchy** (canonical version + rationale
  in `style.py`'s header block):
  1. **Primary** `ACCENT_FILL` (deep blue) — data/bars/fills; a one-colour scene uses this.
  2. **Highlight** `ACCENT_GOLD` — the "notice this" accent (highlights, medians, peaks).
     Reserve it; don't spend gold as a generic categorical fill.
  3. **Categorical** — several colours at once: pull `CATEGORICAL_PALETTE` in order (warm
     GOLD/ORANGE/RED, then cool GREEN/PURPLE/PINK). No fixed meaning.
  - **Semantic score colours are NOT accents:** points=green, zeroed/loss=red live in the
    *video's* `config.py` (`SCORE_GREEN`/`SCORE_RED`, deliberately darker) — don't reuse
    `ACCENT_GREEN`/`ACCENT_RED` for good/bad.
  - Don't introduce one-off hex unless asked; a genuinely new shade goes in `style.py`,
    not buried in a scene.
- **Text ENTERS with `FadeIn` — NEVER manim's `Write` (or `AddTextLetterByLetter`).**
  The house entrance is a plain `FadeIn(label)`. Whether a given KIND of text (a title,
  a caption) also drifts in, and whether it arrives with its content, is that VIDEO's
  convention: read it off the sibling scenes (§ Never invent a convention mid-video),
  never off this sentence. yahtzee and hangman use `Write` nowhere in their scenes. `render --check` lints for it. (Bit us on wordle 01: three "N guesses" labels
  shipped with `Write`, which draws the glyph outlines stroke-by-stroke — not our look.)
- **ALL text goes through `crisp_text`/`crisp_paragraph`** — never raw `Text(...)`. They
  render at brand `FONT` (defaulted now) and supersample. Match a neighbouring element's
  `font_size`/`color`; a number in an asset (e.g. a scorecard cell) uses that asset's
  size/colour, not your own. (Symptom this prevents: text in manim's built-in font
  because a hand-built `Text` omitted the font — subtly wrong next to everything.)
  - **`crisp_text` no longer wraps long strings — this is FIXED in `style.py` (don't
    re-apply the old build-small-and-scale workaround).** Root cause (worth knowing): manim
    wraps a `Text` at `config["pixel_width"]` — a RESOLUTION-dependent pixel count
    (144p=256, 480p=854, 1080p=1920) — and caches the SVG by a hash (`Text._text2hash`)
    that EXCLUDES it. Combined with crisp_text's up-to-240pt supersample (wide in Pango's
    raster), a long title wrapped at LOW resolution, and — the nasty part — a low-res
    `--very-fast`/`--fast` preview BAKED a wrapped SVG that then persisted into the 1080p
    render (the final render alone was fine). `crisp_text`/`crisp_paragraph` now pin the
    Pango wrap width to ∞ during the `Text` build (`_no_pango_wrap`), so a single-line
    string renders on ONE line at EVERY resolution. So just call `crisp_text(text,
    font_size=…)` directly — no `scale_to_fit_width`, no word-by-word layout, no pre-built
    title mobject. If you ever DO see a wrapped title, it's a STALE cached SVG from before
    the fix: delete the `media/texts/` dirs once and re-render. Real multi-line still uses
    `crisp_paragraph` (explicit newlines; Pango honours those regardless of width). (The
    old workaround bit us on `05optimal`'s title and again on scene 22's; the fix removes
    the whole class.)
  - **Aligning SEVERAL strings on one line (a table row/column, a row of labels)? Anchor
    them by BASELINE, not `.move_to()`.** `crisp_text`/manim `Text` CENTRE each string's
    bounding box, so ascender/descender words (`jog`, `say`) drift up/down off the line
    when centred at the same `y` — and a word won't line up with the number beside it.
    Use `crisp_text(s, …, baseline_at=(x, y))` (or `place_on_baseline(mob, (x, y))`,
    both in `style.py`) to sit the string on its text BASELINE (descenders hang below), so
    a row/column of mixed strings lines up. Bar labels get this via
    `get_bar_chart(baseline_labels=True)`. A SINGLE isolated label doesn't need it — this
    is specifically for a set that must share a line. (Bit us on hangman 18: bar labels,
    then the beat-a table, both centred so descender words rode ~0.07u high.)
  - **A COUNTING / animated number WITH a label → use `CrispCounter` (style.py); do NOT
    hand-roll it.** `CrispCounter(prefix, tracker, left=…, y=…, font_size=…)` builds the
    WHOLE "Average Misses: 4.23" as ONE `crisp_text` on a FIXED left edge, `become()`-driven
    from a `ValueTracker` (label + number share a baseline for free, no per-frame resize),
    and `.count(scene, value, run_time, flash=…)` animates it with the number flashing
    green-up / crimson-down (`flash="none"` for an undo). The failure mode it prevents:
    splitting into a label mobject + a separate number you then hand-align (baselines drift,
    the counter jitters/resizes as digit widths change) — which recurred across scenes/videos
    and cost scenes 05 & 18 a pile of round-trips before it became this helper. If you need
    something the helper can't do, EXTEND it (a backwards-compatible param), don't re-hand-roll.
- **Panels sit on a card** — `get_card`/`card_behind` (`bpkfigures/card.py`) for the
  standard rounded surface, over a raw `RoundedRectangle`.
- **To spotlight element(s), use the shared `highlight()`** (`bpkfigures/highlight.py`,
  exported via `from config import *`): fades a tinted (`ACCENT_GOLD`) overlay onto the
  targets, HOLDS ~1s, fades out. Targets are Mobjects or `(center, w, h)` regions.
  **Default to HOLD, not a flash** (the user's near-universal preference); `pulse=True`
  for a there-and-back flash (e.g. a highlight that WALKS across rows), `persist=True` to
  fade in and leave it. `Scorecard.highlight_rows` (thick border + bold label) follows
  the same hold-by-default rule. Don't hand-roll `FadeIn(rect, rate_func=there_and_back)`.
- **Emphasise by DIMMING THE REST, not just bolding the focus.** To spotlight element(s)
  in a group (chart lines, bar rows, list items), fade every OTHER member to ~0.2 opacity
  while the focus stays full. `save_state()` each before dimming, `Restore` after, so each
  returns to its own opacity (a 0.85-tint bar comes back to 0.85). The house move in
  scenes 07/08. (Complementary to `highlight()`: dim when emphasising one OF a group;
  overlay against an un-dimmed field.)
- Changing these shared defaults still follows the "ASK before editing `bpkfigures/`" rule.
- **Promoting a value to `bpkfigures/` is FORWARD-LOOKING — do NOT retroactively rewire a
  previous video's config to reference it.** When you lift a colour/constant into shared
  `style.py` (or another shared module), new and in-progress work uses the shared name, but
  leave already-shipped videos on their own literals. A same-value refactor still risks a
  finished video's render, and the DRY benefit isn't worth touching shipped work. Rule of
  thumb: as long as we don't break a previous video, config changes apply going forward only.
- You can reference any video's files on disk even if not in the workspace — "Do this
  like the Battleship video" always works.

## New video / new machine
Use `/new-video <name>` to scaffold a new video, and `/sync-videos` to set up a
second machine. The operational specifics (account, machine layout, private-repo
mechanics) live in the private companion file that auto-loads alongside this one
via the import below (a symlink to the `dotclaude` repo; absent → notes skipped):

@CLAUDE.private.md

## Concurrent sessions — one shared branch (NOT per-scene branches)
The user works several scenes at once as **multiple chat tabs in ONE VSCode window**.
The extension CANNOT scope a tab to its own folder — every tab shares the window's
working directory, hence ONE branch. Per-scene branches are fundamentally incompatible (a
tab switching branches yanks the others' files and any in-flight render — real breakage
here: a render used another branch's older scene file, a mid-render switch crashed a
snapshot save).
- **Keep ALL concurrent work on ONE shared branch — `main`.** Different scenes are
  different files, so tabs don't collide; do NOT create `scene-NN-*` branches.
- **Commit with a PATHSPEC, don't just stage by explicit path — `git commit <paths> -m
  …`, never a bare `git commit`.** Staging by path (`git add animations/scenes/NN<name>.py`,
  never `git add -A`/`.`) is necessary but NOT sufficient: a bare `git commit` commits the
  whole INDEX, and on the shared working tree another tab (or a running `/push-videos`) may
  have OTHER files staged — so a bare commit sweeps them into yours even though your own
  `git add` was clean. Naming the paths on the `commit` itself (`git commit path1 path2 -m
  …`) builds the commit from just those paths' working-tree changes, ignoring whatever else
  sits in the shared index. (Bit us 2026-08-08: a bare `git commit` of a scene, run while a
  `/push-videos` was in flight in another tab, swept staged solver-output JSON into the
  scene commit — harmless data-wise, tracked anyway, but a mixed, mislabeled commit.)
- **Shared resources** (`bpkfigures/`, `config.py`, `assets/`): don't have two tabs
  editing the SAME shared file at once — sequence those. (Editing a shared file while
  another tab merely renders is fine.)
- Per-scene branches ARE possible but ONLY via git worktrees in SEPARATE windows — more
  window management than the user wants, so reach for it only if truly isolated branches
  are needed.
- **A thread about ONE scene gets named after it — so OPEN the first reply with a
  paste-ready `/rename` line.** With several tabs open, the user wants each tab's name to
  START with the scene it covers, number included (`07dynamic_programming …`). The agent
  CANNOT set a thread title itself — no tool or hook can (checked against the Claude Code
  docs, 2026-09-30); only the user's `/rename` or the session picker can. So the first
  reply in a scene thread begins with the command built from the scene's file stem, e.g.
  `/rename 07dynamic_programming`, for the user to paste. Once per thread; skip it for
  threads not about a single scene.

## Where instructions live (which CLAUDE.md, and CLAUDE.md vs memory)
How the user wants the agent to record things worth remembering:
- **General/cross-video preferences go in `bpkfigures/CLAUDE.md` (this file), NOT a
  video's.** Anything about how the agent works in general — conduct, workflow, tooling,
  process, instruction-following — belongs here so it loads for every video; a video's
  own `CLAUDE.md` is ONLY for rules specific to THAT video (script, layout, assets). When
  unsure, treat it as general and put it here.
- **Be PROACTIVE about recording a video's conventions in its CLAUDE.md as they emerge —
  don't wait to be told.** The moment a reusable decision crystallizes (a recurring
  layout/colour/naming/helper pattern, a "we always do X for this prop," an ambiguity the
  user just resolved that the next scene will hit), capture it — in that video's
  `CLAUDE.md` if specific to it, or here if general. The tell: you just GREPPED another
  scene to copy how it did something, or the user clarified a choice that ISN'T a
  one-off. Record the video-specific factual ones proactively and say you did; for a new
  BEHAVIOURAL rule, propose the text and ASK first (§ Following instructions). Either way
  SURFACE it in the moment — else the convention lives only in one scene's code and the
  next scene re-breaks it.
- **RECORD-ON-CORRECTION: when the user corrects a TERM or CONVENTION you misread, write
  its definition into the right CLAUDE.md THAT TURN — don't just fix the one instance.**
  A misunderstood domain term ("written font" = the hand-drawn chalk strokes, not the Inter
  `crisp_text`) or a convention you got wrong is a re-guess waiting to happen in the next
  scene or the next video; fixing only the current use leaves the wrong assumption live.
  Recording the DEFINITION (video-specific → that video's CLAUDE.md; general → here) puts
  it in-context for every future session, so it can't be re-guessed. This is a FACTUAL
  correction, so record it proactively and say you did (it's not a new behavioural rule
  needing approval). The tell: the user asks some version of "do you not know what that
  means?" — that means a definition is missing from the docs. (Bit us: "written font" was
  guessed as Inter through two builds; the fix was the definition in the video CLAUDE.md,
  not just the one swap.)
- **Default to CLAUDE.md** for anything the user wants the agent to know: loaded every
  session and synced across machines via git — unlike memory, which is local to one
  machine and only surfaces via recall. When unsure where something goes, don't
  deliberate — put it in CLAUDE.md and say so.
- **Use memory ONLY for facts that genuinely can't be committed** (private URLs,
  credentials) AND that have a clear, nameable trigger for the memory's `description` so
  recall fires. If it's private but its trigger is fuzzy, don't silently rely on memory —
  say so and ask the user to re-mention it when it comes up.
- **TRIP-WIRE: about to write a learning to MEMORY? Unless it's an uncommittable secret,
  STOP — it belongs in a committed doc.** A correction, a workflow/tooling habit, a "do X
  next time" — memory is the WRONG home (machine-local, unreviewed, invisible to your
  curation; it won't reach the other machine). It goes in a CLAUDE.md, or — when it's
  about a slash command's behavior — in that command's file under `dotclaude/commands/`
  (which syncs to the desktop; memory does not). Reaching for memory to record a habit is
  itself the drift to catch. (Bit us 2026-07-25: two `/push-videos` learnings — the
  commit-sweep rule and the bare-invocation rule — got filed in machine-local memory
  instead of the command file; migrated to `push-videos.md`/`sync-videos.md`.)
- The public GitHub repo intentionally shows how the user works, so workflow/preference
  content in committed CLAUDE.md is fine — reliable loading beats repo cleanliness.
- **Never write the user's real name (or other personal identifiers) into any public-repo
  file** — `bpkfigures/` and the video repos are public; refer to "the user." Identity
  facts belong only in the private `dotclaude` repo (pulled in via `@CLAUDE.private.md`).
  **The ONE exception is a video's credits** (`98credits.py` `CARDS`): the user's name
  goes there as they give it, since it is on screen in the published video anyway (the
  user's call, 2026-11-21).

## Shell commands — keep them allowlist-friendly (agent)
The allowlist covers the core loop (`render`, `manim`, `ffmpeg`/`ffprobe`,
`grep`/`rg`/`ls`/`cat`/`head`/`tail`/`wc`/`sort`/`tr`, `cd`/`echo`/`mkdir`). Friction
comes from working AROUND it.
- **A permission prompt is NOT a reason to SKIP a genuinely useful action.** If a task
  needs data or a tool behind a prompt — a DB read, a query, running a helper — DO it;
  a one-off approval for a legitimate action is cheap. This whole section is about
  avoiding UNNECESSARY prompts where a promptless path ALREADY EXISTS (bare git over
  `git -C` in-workspace, the right tool over an ad-hoc heredoc) — it is NOT license to
  decline necessary work because it would prompt. If a prompt-gated action RECURS, make
  it frictionless by adding an allowlist entry (as with the analytics venv), don't just
  keep avoiding it. (Bit us: held off querying the `analytics` DB for a real view count
  because it "would prompt" — should have just run it, and added the allow-rule.)
- **BUT hitting an unexpected blocker and pivoting to a DIFFERENT or OUTWARD-FACING
  workaround is a STOP-AND-FLAG moment — not a silent route-around.** The rule just above
  ("don't skip sanctioned work over a prompt") is NOT license to quietly work around a
  FAILURE. When the intended path breaks — a missing key/credential, a 403, an
  unavailable tool — and you're about to switch to a materially different approach,
  especially an outward-facing one (SCRAPING a page, a new external source/service, an
  action that leaves the machine), STOP: surface the blocker (a missing local secret is
  itself useful info about the setup) and get the user's call BEFORE proceeding. Reach
  confidently for the SANCTIONED path even if it prompts; PAUSE before an unsanctioned
  detour. (Bit us: the local `analytics` Data-API key was missing, so instead of saying
  so, silently scraped a channel page for a video's avatar — should have flagged it.)
- **Chains auto-approve when EVERY subcommand is allowlisted.** Claude Code splits on
  `&&`, `||`, `;`, `|`, `&` and newlines and checks each piece independently, so a chain
  of allowlisted read-only commands does NOT prompt. What DOES force a prompt:
  - **`cd` + `git` in one compound command ALWAYS prompts** (a hardcoded safety rule) —
    the #1 source of needless prompts here. The Bash **cwd persists between calls**, so
    NEVER `cd "<repo>" && git …`; `cd` once in its own call (or rely on the current dir),
    then run each `git add`/`commit`/`push` STANDALONE.
  - **Any non-allowlisted subcommand drags the whole line into a prompt** — usually
    ad-hoc python (`python3 <<EOF`, `.venv/bin/python script.py`). Don't shell out to
    throwaway python: use Edit/Write + the tools, or a FIXED `-m` module — JSON via
    `python3 -m json.tool <file>`, peek solver `.npz` via `python -m bpkfigures.inspect_npz
    <path>` (safe, `allow_pickle=False`); NEVER ad-hoc `python -c`/heredoc.
  - **Subshells `( … )`, `$( … )`, `for`/`while` loops, `watch`/`xargs`, `find
    -exec/-delete`** never auto-approve — split into separate calls (classic traps: a
    one-liner verification loop, the `( cmd || fallback )` idiom).
  - **A REDIRECTION forces a prompt regardless of target** — `>`/`2>`/`>>`, even
    `2>/dev/null`, because it can write a file. Pipes are fine (per-subcommand), so
    `render … | tail` auto-approves; just never append `2>/dev/null` to a command you
    want auto-approved.
- No syntax allowlists a compound pattern (rules are per-subcommand), so the fix is
  always behavioral: standalone calls + the right tool. Prefer the clean single-command
  form (`rg PATTERN <path>` over `cat … | grep`; `pip show X` over `pip list | grep X`;
  `git log -n N` over `git log | head`).
- **Explore/search with the Grep/Glob/Read TOOLS, not bash `find`/`grep -r`/`cat`/`sed` —
  and NEVER delegate a broad bash sweep.** The tools don't touch the allowlist so never
  prompt; bash `find`/`sed`, `xargs`/subshells, and any space-path (`"My Documents"/…`,
  the quote breaks the allowlist glob) prompt one at a time — worst CROSS-REPO (reading
  `battleship/` needs space-paths). A general-purpose subagent defaults to bash and fires
  DOZENS of prompts; do repo lookups INLINE with Grep/Read, or constrain a subagent to
  ONLY Grep/Glob/Read.
- **Edits/Writes in the project tree auto-approve** — so before a MAJOR rewrite, commit
  first (the prior version is then recoverable). Deletions (`rm`) and `pkill`/`kill` stay
  gated — don't reach for process-killing as a normal step; if a render seems stuck,
  prefer `run_in_background` + waiting.
- **Syntax-check a scene with `render NN --check`** (instant AST parse of the scene +
  `assets/*.py`, no manim — not `python -c "import ast"`). It also runs the warn-only
  `bpkfigures/lint.py` (flags a raw `Text(...)`, an inlined-hex/palette colour, a one-use
  `run_time` local): a `[lint] file:line` is a nudge, never a gate. When you add a
  mechanical convention, prefer a check there over more prose.
- **For a BACKGROUND render, READ the task's `.output` file** (Read tool) — don't build
  `render … > log; grep` chains (the redirect prompts) or `until grep …; do sleep; done`
  polls (the harness notifies on completion). **Confirm cwd is `scenes/` before a
  background render:** ANY git command (even `git -C`) leaves cwd at the repo root, so a
  later `render NN` fails with "No file matching NN*.py" (visible only in `.output`) —
  re-`cd scenes/` in its own call before every background render batch that follows git.
- **Grab render frames with `render … --frames … --extract`, then READ the PNGs** (Read
  tool) — one allowlisted call, no re-render, no hand-rolled `ffmpeg` chains.

## Never destroy work you did not create (agent)
Two moves are almost never right, and both destroyed real work in one session:
- **NEVER kill by PATTERN — `pkill -f <name>`, `killall` — always by the PID you are
  sure of.** A pattern that matches your own stray process also matches the USER's run
  of the same tool, its wrapper, and its `tee`. You cannot tell from `ps` afterwards
  whose was whose, and the honest answer to "did you just kill my run?" becomes "I
  cannot rule it out". If a wrapper prints the pid, kill that pid; if you did not note
  the pid, you have already lost the right to kill anything.
- **NEVER overwrite a results file in place** — no `cat > results.csv`, no `cp` onto a
  log. A run in flight is appending to those, and an overwrite silently discards
  everything it has accumulated AND the evidence that it was running. Write somewhere
  else and move it only once you know nothing is writing there.
- **Both rules bind hardest when you are "just testing".** The damage in both cases came
  from verification steps, not from the work itself — a `--limit 3` that looked like a
  dry run and actually started a search, and a `cat >` that looked like restoring a file
  and actually clobbered a live one. Before any command that kills or overwrites, say
  out loud what would happen if the user happened to be running the same tool right now.

## A measurement is only evidence of what it actually measured (agent)
Before reporting a number, name the QUESTION it answers and check that it is the
question you asked. Three failures in one session (a fourth later), each of which produced a confident,
completely wrong conclusion from a working program:
- **The wrong CLOCK.** `clock()` sums CPU across threads, so a 35-second parallel run
  reported 206 seconds and "parallelism made it slower". Durations shown to a human are
  WALL time; if a program can ever be threaded, it has no business calling `clock()`.
- **The wrong UNIVERSE.** "Possible answers" computed over the 12972-word guess list
  instead of the 2315-word answer list collapsed the very distinction being measured,
  and produced a confident correction that was itself wrong.
- **The wrong REGIME.** A bound was A/B'd on the small word list, where it cannot bind,
  and reported as useless — when the question was whether it binds on the large one.
- **The wrong DIRECTION.** A classifier's errors go both ways, and a check drawn from
  one side of it can find only one kind. Hand-checking the players labelled
  "international" can find false positives, never a missed international, so it says
  nothing about how accurate the labels are. Before calling a check a test of accuracy,
  ask what it would have to look at to find each kind of error, and draw cases from both
  sides. (Bit us 2026-12-20, march-madness: 76 "international" players all held up, and
  the agent called the method sound at the top, "the players who can change the result".
  NBA birthplaces then showed it calls ~16% of foreign-born players domestic, and those
  players could change the result too.)
- **"RUNNING" MEANS COMPUTING, AND THE CLAIM COMES WITH ITS CPU.** A process existing,
  or having its working folder in a repo, is not a job running: terminals, `tail -F`
  windows, idle notebook kernels, a suspended solver (`ps` state `T`) and a supervisor
  waiting for a timer all look like that. Before telling the user a job is running, paused
  or "keeps going", read each process's state, CPU percentage and accumulated CPU time
  (`ps -o pid,stat,etime,time,%cpu,args`), say which job it is by its command line, and
  quote those numbers in the same sentence. A job's own log or status file (its last line
  and the time it was written) is the second witness. Never answer "is X running?" or
  "do we need to restart Y?" from a process list alone. (Bit us 2026-12-28: the agent told
  the user that the newer Mac's march-madness and jenga "runs keep going", from a list of
  processes sitting in those folders. Nothing there was computing: two kbest runs had been
  stopped with checkpoints since Dec 26 and the jenga solvers had been suspended for 12
  days. The user had planned other jobs around it.)
The shared failure is that all four were REAL measurements of something, just not of
the thing being claimed. So: state the claim, state what varied and what was held
fixed, and check the two match before the number reaches the user.

- **A ZERO OR EMPTY RESULT IS THE ONE OUTPUT A BROKEN QUERY AND A REAL FINDING SHARE — so
  validate the probe against a KNOWN-POSITIVE case before reporting it.** A query with a
  guessed field name, a misspelled key, a function that does not exist, or a filter that
  can never match returns *nothing*, and nothing reads exactly like good news: "no defects
  found", "the flag never fires", "every row is empty". The number does not look suspicious,
  which is why this survives review.
  - **The check is cheap and it is the whole rule: run the probe against ONE case you
    already know is positive.** If it does not light up, the probe is broken, not the data.
    A single known-positive costs seconds and is the only thing that distinguishes the two.
  - **This binds hardest on ad-hoc probes**, written to answer one question and never
    tested, against a schema you are reading for the first time. Field names are the usual
    culprit: the same concept is often spelled differently in the source data, the
    intermediate file and the working record, and only one of them is right where you
    looked. Print a sample row's KEYS before filtering on them.
  - **And never assert what a field contains without looking at instances of it.** Reasoning
    about what a value *should* be is not evidence about what it *is*; a claim like "values
    above X are parse errors" needs X's actual rows read, not a plausible story about how
    they got there.
  - The tell: you are about to report an absence — "none", "zero", "no cases" — from a query
    you wrote minutes ago and have not seen succeed at anything.
  (Bit us 2026-09-28, three times in one session, plus a fourth of the related kind. A
  merged-round detector tested `known_answers` on records that never carry it and reported
  0 merges — on a corpus including an episode an agent had already proven had one. A probe
  called a non-existent function and reported that a gate flag never fires; it fires on 7
  rounds. A third read `body` where the file spells it `prose` and reported all 32 rounds
  empty; all 32 were populated and STATED the value in question. And separately, "anything
  above $1,900 in this field is a parse error" was committed to a rules doc without reading
  one of the 32 instances — every one of which was correct, so a validator built on the
  claim would have rejected 32 good rounds.)

- **BEFORE SAYING WHAT A SCENE (OR ANY DOCUMENT) IS ABOUT, READ ALL OF IT — and never
  describe content you have not read.** A title, a summary, a label, a verdict that a
  name is "out of date": each is a claim about the content, so its source is the WHOLE
  `Script.md` section (`## NN` to the next `## `), not a file name and not the first few
  beats. A truncated read (`sed -n` a few lines, `cut -c`) covers what it covers; if you
  chose the window, you chose what you could miss.
  - **When the user disputes a claim, read MORE before answering, not less.** The
    objection is evidence that what you read was incomplete; defending the claim from the
    same fragment doubles the error.
  - The tell: you are naming or characterising something, and your source is its file
    name, or a read you cut short.
  (Bit us 2026-10-10: asked for YouTube chapter timestamps, the agent titled each chapter
  from the scene FILE NAMES, turning `18slant_price` — the SLANT then PRICE strategy —
  into "SLANT's price". Challenged, it read only 18a-18b of the scene, cut to 300
  characters, missed the SLANT PRICE beats entirely, and told the user the file name was
  out of date.)

## A new data source gets an INVENTORY of everything it carries before anything is stripped (agent)
When a project starts reading a source -- HTML pages, PDFs, spreadsheets, video, an API --
the first deliverable is a written list of EVERY kind of information the raw source holds,
not just the text: formatting (colour, bold, size), tables, images, links, alt text,
metadata, layout. For each, say what it appears to encode (measured over a sample, not
guessed) and whether the pipeline keeps it. **Anything dropped that could carry information
is raised with the user at that point**, and the inventory goes in the project's CLAUDE.md
beside the source's entry.
- **Why:** converting to plain text is the default first step, and it silently decides what
  every later stage can ever know. Nothing downstream can notice what was thrown away before
  it existed, so no check, gate or reader catches it.
- **When a problem is being solved the hard way** -- inferring from money gaps or wording what
  some field must have been -- go back to the RAW source and look for whether it states it
  some other way before building the inference.
- The tell: you are writing an HTML-to-text (or PDF-to-text) step, or reading only the `text`
  field of a record that also has the raw markup.
- (Bit us 2026-11-03, wheel-of-fortune: the recaps colour names by seat, wheel values by
  wedge, and solves right or wrong, letter by letter. The extraction read text with the HTML
  stripped, and weeks of work inferred wedges and attributions the colours would have shown.
  Found only when the user mentioned the colours, too late for the video.)

## A new analysis reads data through the project's shared loaders and filters, and its examples are read against the source (agent)
- **Every filter the project's loaders apply is part of what the data MEANS**, not an option.
  A new analysis that walks the data itself (a loop over rounds, records, rows) instead of
  calling the shared loader must apply the same filter -- call the loader's own predicate,
  never re-derive it -- or it reads records the project has already decided are unreliable.
  The tell: you are writing a loop over raw records in a new module, and you have not named
  which loader filter you are applying.
- **A list of examples is read against the source before it is handed over.** Open the raw
  source for at least the first rows and check that what the row claims happened is what the
  source says. A table of examples is a set of claims about individual cases, and one row
  read against its source catches what no aggregate check can.
- (Bit us 2026-11-03, wheel-of-fortune: a table of final-spin solves "with no call first"
  walked the game summary without `load.regular_round_problem`, so 5 of its 7 rows came from
  rounds whose call order the LLM reader had marked inferred. The user found it by opening
  one recap.)

## Anything built to go BACK INTO an existing structure is checked against its return trip (agent)
A timeline cut separately and moved into the main edit, a file merged back, a generated
piece slotted into a pipeline: it is not done until it will fit where it returns.
- **Before building it, read the structure it goes back into** (the main timeline's
  tracks, the file's format, the pipeline's inputs) and build to match.
- **Match it EXACTLY, and add nothing it does not have without asking.** An extra track,
  field or column "to make the work easier" is a mismatch you invented.
- **The handoff names where it goes back and how that was checked**, or says plainly that
  it was not checked.
- The tell: the plan says "then move it into X", and nothing in the plan has looked at X.
- (Bit us 2026-12-01, wheel-of-fortune's Displate ad: the `Ad` timeline was made with
  DaVinci's default tracks, so moved back, the voiceover would have landed on SFX without
  the Voice track's Dialogue Leveler. The fix then added a fifth `VO` track the main
  timeline does not have. The user caught both.)

## Long-running jobs (agent)
- **BEFORE STARTING ANYTHING HEAVY ON A MACHINE, LOOK AT WHAT IS ALREADY RUNNING THERE**
  (the user's rule, 2026-12-28). A build, a solve, a timing run, a table generation: first
  list the busy processes and the free memory and swap on THAT machine (`ps -eo
  pid,ppid,etime,pcpu,rss,args --sort=-pcpu` and `free -g` on Linux; `ps -Ao ... -r` and
  `memory_pressure` on a Mac), and say what you found. If something else is using the
  cores or the memory, tell the user and ask before starting; never start beside it.
  Checking the machine's SIZE (cores, RAM) is not this check.
  - **A timing taken beside another job is not a timing.** Never report one without saying
    what else was running; better, do not take it.
  - The tell: you are about to start a job on a machine, and the last thing you looked at
    there was its specs.
  - (Bit us 2026-12-28, cubing: the agent checked the WSL desktop's cores, RAM and AVX2,
    then ran an FMC timing sample and a 21 GiB vcube table build beside a march-madness
    `kth.py` run with 16 workers that had been going for two days. The timing was
    reported as vcube's speed, the build pushed the machine into swap and slowed the
    user's run, and one `ps` would have shown it.)
- **THE USER RUNS THE COMPUTATIONS — build the machinery, hand over the command, whatever
  you estimate it will cost.** The agent writes the primitives, the gate and the search,
  runs at most a bare CORRECTNESS smoke test (a check script, a toy input), and stops. This
  is NOT scoped to LONG jobs: the size estimate is the AGENT'S, it is routinely wrong in
  both directions, and "this one is only a few seconds" is the exact reasoning that produces
  an unsanctioned run. A request phrased as a RESULT ("start by finding a single solution",
  "let's see which openers win") is still a request for the MACHINERY that produces it — the
  user decides when it runs, on their machine, at their timing. Backgrounding it does not
  make it free; it just hides the decision. The tell: you are about to invoke, on the REAL
  data, the thing you just built. (Bit us 2026-09-02: an Absurdle search was built and then
  run by the agent because it looked small — it took 3.7s, but that was only knowable AFTER
  the run, and one message earlier the same search had been forecast as C-solver-scale work.
  The user: "We've always agreed on me doing the big computations. Why do you keep violating
  this?") This SHARPENS the two rules below, which only fire when the user asks for a command
  or when the job is visibly long; this one fires regardless.
  - **EXCEPTION — BUILDING FOR A SCENE: THE AGENT RUNS IT** (the user, 2026-11-06: "If
    you're building stuff for a scene, you should run it"). A scene's data module
    (`assets/<name>_data.py` writing its cache from already-sanctioned pipeline helpers),
    a render, a cache refresh: run them yourself and report what they printed. The rule
    above is for ANALYSES and SEARCHES whose result is the question (a solver sweep, an
    LLM batch, a new statistic); a scene's cache only collects numbers the user's
    pipeline already defines. The numbers rule still binds: the cache computes nothing new.
  - **EXCEPTION — PREPARING SAVED RESULTS FOR A NOTEBOOK: THE AGENT RUNS IT** (the user,
    2026-12-18: "I'm also happy to have you run computations that are just for preparing
    things to be put in notebooks, while I still do big computations that might require
    some monitoring"). Building or refreshing the files a notebook reads (a store, a table,
    projections, a fit), with machinery and definitions the user has already approved, is
    the agent's to run, when it finishes in minutes and needs nobody watching it; report
    what ran, how long it took and what it printed. **The user still runs the BIG ones**:
    searches, sweeps, solver runs, LLM batches, anything expected to take more than about
    ten minutes, pin the machine or need monitoring. When unsure which side a job is on,
    or when it would overwrite results the user produced, hand over the command. The rule
    above still holds for everything else, and the numbers rule is unchanged: running a
    preparation step never licenses a new definition, metric or analysis.
- **AN UNATTENDED JOB WITH A TIME SPAN ("work through the night", "keep going until 8 am")
  STARTS BY ARMING THE DEADLINE HOOK — before any other work, before the first question.**
  The agent cannot keep itself working: a turn ends the moment it writes a message with no
  tool call, and on open-ended work it reads "I've run out of the ideas I listed" as "done"
  and writes a wrap-up. Intentions, promises and good wording do not survive that; only the
  harness does. So, as the very first step:
  1. Write `<repo>/.claude/work_until`: line 1 the end as local `YYYY-MM-DD HH:MM` (ask the
     time if none was given), then the goal in a few lines, including "when the list runs
     out, think of more" and any limits the user set (e.g. "judge by cv, avoid overfitting").
  2. Check the repo's `.claude/settings.local.json` lists `dotclaude/hooks/deadline-stop.py`
     among its Stop hooks (the template carries it from 2026-12-16; an older copy needs it
     added), and pipe-test it (`echo '{}' | CLAUDE_PROJECT_DIR=<repo> python3
     <dotclaude>/hooks/deadline-stop.py` must print a `block` decision). Delete the
     `.blocks` counter the test leaves.
  3. Tell the user in one line that it is armed, until when, and how to stop it (delete the
     file).
  The hook refuses every stop before the deadline and feeds the goal back (at most 300
  times). **Before the deadline there is no summary, no "morning write-up" and no
  "anything else?"**: running out of ideas means generating new ones (other data, other
  model forms, checks of what is already there), not stopping. The wrap-up is written at
  the deadline.
  - The tell: the user named a span of time, and your next action is anything other than
    writing `work_until`.
  - (Bit us 2026-12-16, march-madness's committee model: asked to "spend the night", the
    agent wrote a "morning summary" at 1 a.m. after one round of ideas; the user, still
    awake, had to ask why, then ask how to stop it recurring, then ask whether anything
    enforced it. Nothing did, and the hook was only built after that.)
  - **THE HOOK STOPS EARLY STOPPING, NOT THE USAGE LIMIT — so pace an unattended job to
    last the span.** The 5-hour usage window still applies, and once it is used up
    nothing runs until it resets, hook or no hook. Before starting, and again every hour
    or so, ask whether the work so far would last to the deadline at this rate. Keep it
    cheap: do lookups and page reads yourself rather than through a helper agent each,
    batch small checks into one script, keep printouts short, and when the context has
    been compacted several times, finish the current step and continue in a fresh
    session from the writeup rather than carrying the long one on. If the limit does
    hit, say so in the writeup with the time, so the gap is not mistaken for idleness.
    (Bit us 2026-12-16/17, march-madness: the night's work ran out of usage at 06:50,
    after seven context compactions and many page-reading helper agents, and nothing
    ran again until the user wrote at 09:17.)
  - **A GOAL, PLAN OR TODO THE AGENT DRAFTS IS NOT AUTHORISATION — NOT EVEN AFTER THE USER
    PASTES IT BACK.** This is the loophole that makes the rule above look satisfied while it
    is being broken. The agent writes "run one 30-episode trial" into a `/goal` it proposes,
    the user pastes that text to start the work, and the agent then treats its own sentence
    as the user's instruction. It is not. **Pasting your text is the user agreeing to the
    SHAPE of the work, not deciding to spend money**, and they are entitled to assume it
    costs nothing unless it says so in money terms.
    - **So a goal or plan the agent writes must never contain an instruction that SPENDS.**
      Write the condition as *"hand over the command to do X"*, and put the PRICE in the
      goal text where the user sees it before agreeing — not in prose after, and never only
      in an estimate stated on the way to running it.
    - **An estimate announced is not approval received.** "This will cost about 11M, here
      goes" is the failure in one sentence: the number was stated, the decision was still
      the user's, and it was taken from them.
    - **The tell:** you are about to cite a goal, plan or TODO as your reason for running
      something, and you WROTE the line you are citing. Whenever the chain of authority
      loops back to your own words, there is no authority in it.
    (Bit us 2026-09-28: the agent drafted three successive `/goal` texts containing "run one
    30-episode trial", "measure shard size at n=15 and n=20, cap at 25M tokens" and an
    "estimate each experiment's cost before running it" line, the user pasted each back, and
    the agent spent **74.5M tokens** across eight agent batches. Asked about it, the agent
    first attributed three of the four batches to "your goals' instructions" — text it had
    written itself. The user: "I had you run those because YOU GAVE ME A GOAL THAT HAD THOSE
    IN THEM. WE HAD TALKED EARLIER ABOUT NOT SPENDING MONEY.")
- **If the user ASKS YOU FOR A COMMAND to run, the deliverable is the COMMAND — hand it
  over and do NOT run it yourself. They asked for it because they want to run it
  themselves.** When the user says "give me a command to X", "how do I regenerate/render
  Y", "what should I run" — give the copy-pasteable command and STOP. Do NOT then execute
  it "to verify", "to prove it works", or "just one to be sure": they explicitly took the
  running for themselves (their machine, their timing, their control — and often to avoid
  clobbering already-finalized outputs like staged `edit_clips/` subscenes, which a
  `--stills` re-render swaps straight into the open timeline), and running it anyway takes
  that away. If a claim needs backing, give the REASONING and tell them how THEY can check
  (e.g. an `ffprobe` compare). This is NARROW and only about the "give me a command"
  request — it does NOT restrict the normal build loop: when you're actively BUILDING or
  ITERATING on the CURRENT scene, do your usual objective verification renders (1-3 fast
  frames for wrong position/overlap/count/clipping) as you always would. The line: "give
  me a command to run" → hand it over, they run it; "work on this scene" → verify as
  normal. (Bit us 2026-08-20: asked for the commands to re-render, the agent ran a render
  itself, twice — the user wanted to run it themselves. Give the command; let them run it.)
- **When the user is at the machine, hand over a copy-pasteable command block
  instead of running a long job yourself** — build → cheap verification gate →
  launch, and state what output confirms success. A multi-hour job pinning every
  core makes their desktop unusable and takes the start time out of their hands.
  When they're away and have asked for results waiting on their return, drive it
  to completion instead; same shape either way.
- **A STEP THAT NEEDS A RUNNING JOB'S OUTPUT IS QUEUED BEHIND IT, NEVER LEFT TO BE
  REMEMBERED.** When work depends on a job still running (the user's or the agent's),
  hand over ONE command that waits on that job's PID and then runs the work, logging
  to a file like any long job (`nohup bash -c 'while kill -0 <pid>; do sleep 60;
  done; ...'`). Never a second command "to start once the first prints DONE":
  nobody is awake when it does. And **every handoff of a run says whether it is the
  last one**, naming what still waits on it and how that will start.
  (Bit us 2026-12-09, minesweeper: the dead-cell run finished in the evening and the
  mines-left tables that needed it, a half-hour job handed over as a separate command
  for later, sat unstarted all night. The user: "we went an entire night with
  nothing running".)
- **Make long jobs survivable**: `nohup` so they outlive the terminal, resumable
  from their own output (skip work already recorded, flush per unit), and logged
  to a file. Pair the launch with a `tail -F` line — capital `-F`, because a
  backgrounded job creates its log *after* the shell forks and `-f` loses that
  race and exits.
- **A long run the AGENT starts logs its FULL output, progress lines included, to a
  file. Never filter what a run prints; filter only when READING the log.** A
  `| grep` on the run itself (to keep the agent's own reading short) throws the
  progress lines away for good, so "how far along is it?" has no answer until it
  ends. Write each step's start, end and exit status to the same log. (Bit us
  2026-12-02, minesweeper: a 1.1-million-guess table was started behind a grep
  that kept only the final line; asked for progress half an hour in, the agent
  could only say "still computing". The user: "I would have assumed that if I
  handed them to you, you'd be able to track progress".)
  - **A run the agent logs to a file uses `python -u` (or flushes every line).**
    Python holds printed lines back when its output is a file, not a terminal, so
    a plain `> log` hides every progress line until the program ends,
    exactly as a filter would. (Bit us 2026-12-03, minesweeper: an engine test ran
    18 minutes into a log that still showed none of its passing lines.)
  - **Every program that may take more than a minute prints its progress as it
    goes** (how far, n of N, and the time), tests and checks included, so "how
    far along is it?" always has a measured answer. Before starting one that
    doesn't, add it. (Bit us 2026-12-10, minesweeper: a correctness test printed
    only once per level, and every estimate of its remaining time was a guess.)
- **EVERY COMMAND A KEEPER, QUEUE OR SCHEDULE WILL RUN UNATTENDED IS FIRST RUN ONCE BY
  HAND, AND WATCHED PAST ITS STARTUP, BEFORE ANYONE LEAVES IT** (the user's rule,
  2026-12-10). The exact command line, not a similar one: copy it out of the script.
  "Past startup" means its first progress or "N to run" line, not merely a live pid.
  A step queued behind another one still gets this check now, not when its turn
  comes, since nobody will be looking then.
  - **And the launcher itself must be able to fail LOUDLY**: it decides "done" from the
    job's RESULT (a row, a DONE file), not from "is it running?" or an exit code;
    retries are capped; giving up writes a file a check can see. In minesweeper that
    is `math/tools/keeper.sh` plus `keeper_check.sh`, which notifies the Mac; reuse
    them rather than writing another one-off keeper.
  - (Bit us 2026-11-23 to 2026-12-10, minesweeper: the desktop's keeper started Hill
    with `--game-log --guess-log`, a pair his port had refused since five hours before
    the keeper was written. It relaunched every 2 minutes, 5,513 times over eight
    days, and was found only because the PC was shut down for a recording.)
- **Assume the machine reboots under you.** Windows Update restarts outside
  active hours. A Scheduled Task pointing at a resume script turns that from a
  lost night into a few lost minutes; pausing updates expires and gets forgotten,
  a resume script does not.
- **A cache that took hours to warm deserves a snapshot path.** If a job builds
  large in-memory state, add save/load for it before the first forced restart,
  not after.

## Building computational tools (agent) — six TELLS, not six principles
These are written as triggers you can notice AT THE MOMENT OF ACTION, because the
principled versions of all three were already in this file and got violated anyway,
four times in one day (2026-09-01). A rule that needs you to realise a situation
matches it is a rule that fires too late. **`math/solver/checkconventions.sh` enforces
the mechanical parts, so run it as a gate rather than relying on any of this.**

- **TELL: you are building a new program by copying the shape of an existing one.**
  STOP and write down every constant, default, print branch, visit ORDER, argument
  check and wrapper the source has, and say for each whether it transfers or is a
  fresh decision. Porting is the activity that SUPPRESSES the noticing every other
  rule here depends on: the source answers each local question before you think to
  ask it, so "what does the old one do?" silently replaces "what does THIS problem
  need?". (Bit us: a new solver inherited `MAXD 20` sized for a 2315-answer problem
  into an 11.9-million-answer one, a print branch that dropped the average because
  the ORIGINAL divided by 2315, a sweep with its ordering removed, an unchecked
  `--depth-max` that corrupted memory, and an opener literal imported from a
  different problem's optimum.)
- **TELL: you are about to hand over a bare `./binary --flags ...` command line.**
  A tool is NOT DONE until something knows how to run it with its output going
  somewhere durable — the wrapper is part of the deliverable, not a nicety. Check
  the sibling tools: if every one of them has a `run-*.sh` and yours does not,
  that is the bug, and handing over the raw command line is how it stays hidden.
  (Bit us: a solver shipped with no wrapper and an optional `--out`, so a full day
  of multi-hour runs printed their answers to a terminal and saved NOTHING. The
  "do not hand-roll the command line" rule was already in this file.)
- **TELL: you are writing or porting a program whose results the user will run for
  longer than a few seconds, or look at in a notebook.** Before the search, build and
  CHECK three things, and write them in the first handoff:
  1. **It saves every result itself** — not behind a flag, not left to a wrapper the
     user must remember: one file per result under `math/data/shared/<solver>/`, written
     to a temporary name and renamed when complete, recording the build (a hash of the
     source) and the command, with the NUMBERS as data a loader reads (a CSV row, a JSON
     line), and the printout beside them. A run whose result is saved by the same build
     prints it instead of recomputing. It prints progress while it works (§ Long-running
     jobs).
  2. **The notebook reads it through a loader that never computes** (the notebook rule
     under § Repo layout). Look at how this video's, or the previous video's, notebooks
     get their numbers before designing anything, and ASK how the user will run it and
     where they will look at results.
  3. **A check that FAILS if either breaks**: run the program into a scratch directory
     (an env var redirects its output, so checks never touch the real results), read the
     files back through the loader, and compare every number with the solver's own
     answer; plus a second run that must reuse the file. Prove the check against a
     deliberately broken loader before trusting it.
  **A port is the most dangerous case**: "prints exactly what the old program printed"
  carries over the old program's missing persistence and passes every equivalence check
  while doing it. List what the source does with its output as one of the things that
  does NOT transfer by default. (Bit us 2026-12-15, jenga: the solver had only ever
  printed since it was written on Dec 4; the C port was checked byte-for-byte against
  it, so the check certified the gap; a day of the user's looped runs, hundreds of
  them, printed to terminals and saved nothing, and the notebook recomputed everything
  in its kernel. It was the SECOND time: the TELL above was written after the same loss
  on another solver, and did not fire because the program "already existed".)
- **TELL: you are about to add a feature to code that nothing can contradict.**
  Build the differential test FIRST. For search and optimisation code the error
  rate is not uniform — it tracks whether an oracle exists. Where one did, subtle
  real bugs surfaced immediately; where none did, four shipped in a day and the
  USER found three of them. The best oracles are free: a new fast path must equal
  the slow path it replaces, a symmetry collapse must equal the un-collapsed
  search, a progress counter must total the thing it counts. If you cannot name
  what would prove the change wrong, you are not ready to write it.
- **TELL: you are changing a SHARED helper's BEHAVIOR (an ordering, a default, a
  visit sequence, a format) to suit the ONE caller in front of you.** STOP and
  enumerate EVERY caller — a behavior that is right for one can be wrong or
  nonsensical for another. Scope the change to the caller that needs it (a
  flag/param); do NOT flip global behavior for all of them, and do NOT change "the
  entire system" to serve one task. A one-task need is a one-task change. The unit
  of review for a shared-function edit is every caller, not the one motivating it.
  (Bit us: a BISECTION visit-order was added to the shared `sweep_order()` for the
  exhaustive sweep's stopped-run sampling — correct THERE — but `sweep_order()` also
  feeds `--optimal-only --topk`'s opener SELECTION, where "dispatch the hardest
  opener second" made `-k 2` examine the single WORST opener, `immix`. It shipped
  because nothing asserted topk still picked the best splitters, and survived until
  the user saw `immix` in a run. The fix was the one-line scoping the original
  change should have had: `sweep_order(bisect)`, bisection for the full sweep,
  ascending for topk.)
- **TELL: you are writing a run that computes something expensive per event (per
  game, position, cell) and saves only a TOTAL.** STOP: store the per-event values
  (locally and gitignored if large, in chunks, with a DONE marker), and derive the
  totals from that store. A new question, or a changed definition (a tolerance, a
  cap, a tie rule), then READS the store instead of re-running the expensive part.
  Store what the computation already finds on the way, not only its winner (every
  candidate's score, not just the best one), since the next definition usually
  picks differently among the same candidates. The totals rebuilt from the store
  must reproduce the files they replace byte for byte. (The user, 2026-11-23: "we
  should have been storing a lot more from the start". Minesweeper's guess-pattern
  runs kept only each pattern's count, so every new tolerance, cap, tie rule and
  interior row re-ran the pattern search for hours, and "which options were on the
  board when this one was picked" needed every other cell's pattern, which had
  never been kept.)

## The Battleship video is the model
Match its visual look and its **sparse on-screen text** — not necessarily its
exact animation primitives. Render ONLY text the script's column 2 explicitly
calls for; no titles/labels/narration that weren't asked for.
- **A number or phrase in the VOICEOVER (column 1) does NOT license putting it ON
  SCREEN — column 1 is what's SPOKEN, column 2 is what's DISPLAYED.** This is the single
  most common way "text not in column 2" sneaks in: a beat's narration cites stats ("__%
  of words start with a consonant", "the 2nd letter is a vowel __% of the time") and the
  agent captions them onto the view — but column 2 only asked for the view/chart. Show
  ONLY what column 2 names; the narrated numbers are HEARD, not captioned. (A chart/view's
  own CANONICAL title from an established convention — e.g. the letter view's "Location
  Frequencies" — IS part of the view and fine; a fresh number, callout, or explanatory
  label is not.) Corollary: a chart the script DOES call for (a pie, a bar) inherently
  shows its value — that's the chart, not an added caption. If you think an extra on-screen
  number/label would genuinely help, ASK; never add it silently. (Bit us repeatedly on
  hangman scene 08: captioned the voiceover's start/end/2nd-position percentages onto the
  frequency grid the script only asked to "put in".)

## Scene structure (LAZY per-subscene building)
- **Build lazily, in the OWNER subscene — not up front in `setup_scene`.** Each
  subscene builds the mobjects it OWNS (the ones that first appear in it) as
  `self.<name>`, via a `_setup_<name>()` helper called at its start; `setup_scene`
  holds ONLY things on screen from frame 0 (often empty). Why: a snapshot pickles
  the whole scene state, so front-loading makes every snapshot heavy and makes any
  `setup_scene` edit invalidate EVERY subscene — lazy building keeps snapshots light
  and localizes invalidation to the owner subscene onward.
- **Carry-over is automatic — don't rebuild.** An object left in `self` is restored
  (same object + mutated state) when the next subscene loads the snapshot, so later
  subscenes just REFERENCE `self.<name>`. Rules: every reused object needs a `self.`
  handle; ONE owner per object (a second `self.foo = …` silently replaces the carried
  one — a real bug); drop a consumed carry-over (`self.foo = None`) to keep snapshots
  light.
- **A TRANSITION between two framings/states is a SEAM — design it FIRST, working
  BACKWARDS from the more-constrained end.** When a scene morphs between two setups (a
  full-frame chalk game → a zoomed-in decision tree; one board layout → another), the hard
  part is the INTERFACE, not either side. Before polishing either, ask: what must stay
  CONTINUOUS across the seam? — usually the CAMERA, sometimes a shared prop's scale. Then
  make ONE side CONFORM to the other's frame so nothing is bridged mid-animation; do NOT
  build each side in its own natural frame and reconcile them with a moving camera / scale
  ramp during the transition. **A moving camera re-projects EVERYTHING**, so any element not
  explicitly counter-animated to it drifts/pops — every element becomes its own coupled
  sub-problem, and you'll chase symptoms forever (see TRIP-WIRE #2). Concretely: PIN the
  camera at the downstream pose (e.g. the dive's start) for the whole run-up and BUILD the
  upstream content INSIDE that fixed frame (a small design-coords→frame-coords mapping);
  if the camera genuinely must move, ISOLATE the move (nothing else animating during it).
  Corollary: when several beats will hand off to a fixed downstream setup, PROTOTYPE THE
  SEAM before finishing the downstream scene — building the downstream piece first hardens a
  frame without de-risking the interface that actually breaks. (Bit us 2026-08-07: bridging
  a full-frame chalk game to a width-3 tree with a mid-transition zoom coupled every element
  — ~a dozen rounds of band-aids; pinning the camera at the tree pose and placing the chalk
  game in that frame turned the whole transition into a clean in-frame morph in one change.)
- **A `@subscene` BODY should read as ANIMATION — push construction into
  `_setup_<name>()`** (called at the body's top to build every mobject it OWNS); the
  body is then just `self.play`/`self.wait`. If it can go in setup, it should. Only
  THREE kinds of code stay in the body: (1) offscreen ENTRANCE positioning that
  depends on carried-in geometry (build at home in setup, `shift` offscreen, animate
  back in the body); (2) a mobject carrying a LAMBDA updater (`always_redraw(lambda …)`
  / `.add_updater(lambda …)`) — the lambda can't be pickled (a BARE `ValueTracker`
  pickles fine → build in setup, attach the updater in the body); (3) construction
  whose geometry only exists AFTER an earlier play in the same subscene.
  `scenes/05reductions.py` is the model.
- **Subscene continuity:** a subscene starts from the previous one's END state.
  Anything not on screen at the previous subscene's end must be ANIMATED IN at the
  next one's start (don't silently `add` — it pops); things appearing together animate
  in together.
- **How a scene ENDS depends on what follows in the script.** If it cuts straight to
  another animated scene (NOT followed by a talking head `THA`–`THL`), the last
  subscene must end with NOTHING on screen (fade/clear out) so animated scenes never
  hard-cut between two full frames. If a talking head follows, it may end with content
  on screen (the head covers the transition) — usually restore any mid-scene emphasis
  (dimmed/hidden elements) to the clean end state. Check the script's segment order.
- **How a scene STARTS follows the same rule, the other way round** (the user's rule of
  thumb, 2026-11-09): a scene that comes right AFTER a talking head starts with its first
  content ALREADY ON SCREEN (built in `setup_scene`, no entrance), because the head covers
  the cut. Only a scene that follows another animated scene brings its content in. (Bit
  us on wheel-of-fortune 08: after THE, the board was planned to rise from the bottom.)
- **A scene that opens on the PREVIOUS scene's last frame REBUILDS that frame live** (the
  user's call, 2026-11-09, for wheel-of-fortune 10 opening on 09's end): load the previous
  scene's module by path (`importlib`, as 09 loads 08) and build its end state in
  `setup_scene` from that module's own constants, data and helpers, so the frame follows
  the previous scene as it changes. Not a PNG still: a still goes stale the moment the
  previous scene's last beat changes, silently. The one exception is a frame a 2D scene
  cannot build (a 3D scene's camera view: 07 opens on a still of 06), and then the scene
  DECLARES it, `OPENS_ON_STILL = ("06", "../assets/<name>.png")` at module level, and
  `render` keeps the PNG equal to the last frame of the source scene's newest 1080p render
  of its last subscene, after rendering the source and before rendering the dependent
  (2026-11-13: 07's hand-refreshed still sat four days stale, and its docstring's refresh
  steps named a beat letter that relettering had moved). Check the rebuilt frame against a
  render of the previous scene's last frame.
- **A transient annotation you ADD (footnote, callout, one-off caption) has a BOUNDED
  lifetime — fade it OUT by scene end (or when its context ends); don't leave it
  lingering into unrelated beats.** This holds even when the scene's PERSISTENT content
  (a card, a board) stays on through a following talking head — a one-off note isn't
  that content, so plan its exit when you add it. Default answer to "should this come
  out?" is YES, by scene end, unless the user says it stays.
- **Every subscene is auto-framed by a static hold — do NOT add your own start/end
  wait.** `scene.py` plays one leading `self.wait(SUBSCENE_HOLD=1.0s)` per render plus
  one trailing hold after each subscene (so adjacent subscenes share a SINGLE 1s pause,
  not two). A subscene body must NOT begin or end with `self.wait(...)` — it stacks on
  the framework's hold and doubles the pause. Mid-subscene pacing waits are fine.
- **SPEED lives in manim; DWELL lives in the EDIT — the subscene clip is the unit, and
  the pause BETWEEN subscenes is a stretchable still, not frames we render.** This is the
  house default (see `render … --stills` under § Rendering and the workflow in
  `PUBLISHING.md`): each subscene stages as its own clip — TRIMMED so it starts as its
  animation starts and ends as its animation and sound end — beside a PNG still of the
  hold, and the editor stretches that still to hold as long as the voiceover needs.
  The 1s `SUBSCENE_HOLD` at each end of a RENDER exists only so `render NN all` can
  stitch a whole scene (a testing aid); `--stills` cuts it off the staged clip. It is
  **not** the real pause length — never lengthen it, or add a trailing `self.wait`,
  to "leave room" for narration. That room is made in DaVinci. What belongs in manim is how fast a thing
  MOVES (`run_time`); how long the frame SITS is not a manim knob at all.
- **Sound effects: `self.sfx("name")`, beside the animation it belongs to — NEVER
  `self.add_sound`.** The effect is baked into that subscene's mp4, so `--stills`
  carries it into the edit with the clip and a re-render swaps it in.
  `PUBLISHING.md` § Sound effects has the DaVinci half.
  - **The library is `music-library/sfx/`** — the private repo, as for music, and for
    the same licensing reason. 48 kHz mono 16-bit `.wav`, head silence trimmed,
    **normalized once at author time**, logged in that repo's `catalog.md`. So the
    usual call is a bare `self.sfx("click")`; `gain` (dB) is the exception, not the
    habit. `BPK_SFX_DIR` points at a scratch directory for trying one out. A name
    that does not resolve RAISES — and `render NN --check` resolves every literal,
    so a typo costs a second rather than a render.
  - **A cue belongs on an ANIMATION BEAT, not in the 1s hold at either end.**
    `--stills` trims both holds off the staged clip, so a cue in EITHER one is
    silent in the edit (and one in the trailing hold is also dropped from
    `render NN all`). The render warns when one lands in either.
  - **A sound over a DWELL is out of scope for manim** — dwell is a stretched still
    whose length does not exist until the edit (§ SPEED-vs-DWELL above), so anything
    playing across a hold is a DaVinci-track effect. manim owns sound INSIDE a clip.
  - **`sfx()` in `setup_scene()` is a hard error**, because setup runs live in a full
    render and inside the skipped replay in a subscene render — the cue would play in
    `render 01` and vanish from `render 01d`.
  - `render … --no-sfx` renders without them. Not `--no-sound`, which is the chime.
- **Every `run_time` is an explicit NUMBER inlined at the call — not a one-use local.**
  Write `self.play(…, run_time=1.2)`, not `rt = 1.2` … `run_time=rt` (the point is the
  user tweaks the literal in place). Pass an explicit `run_time=` to every `self.play`
  (don't rely on manim's 1.0 default); a HELPER that plays takes a `run_time` PARAMETER
  passed the literal at the call site — never a hardcoded run_time buried where the
  caller can't reach it. The ONE exception: a named local for the lockstep case (the
  SAME value driving several same-length plays in sync).
  - **NEVER put a `run_time` at MODULE level (top of the scene file).** run_times live at
    the `self.play` call site as inline literals. The only exceptions — the lockstep-loop
    named local and the dense-subscene helper parameter — both live INSIDE the owning
    subscene. If a value genuinely must be a named variable, it goes at the top of that
    SUBSCENE, never the top of the file: a file-top run_time constant is unreachable from
    the call the user is retuning, and (unlike a layout/position constant, which is
    module-level so the snapshot digest captures it) a run_time has no such reason to sit
    there. So a `ROW_TIME = 4.0` / `ZOOM_OUT_RT = 4.0` at file top is off-convention —
    inline it at its call, or make it a subscene-local for the lockstep/helper case.
- **A TIMING FRACTION IS A RUN TIME IN DISGUISE — write the moment in SECONDS.**
  `squish_rate_func(smooth, 0.55, 1)` on a 2.0 s play means "starts 1.1 s in", and no
  one tuning the beat can read that. A helper takes the moment as a keyword in seconds
  (`rest_starts_at=1.1`) and divides by its `run_time` itself, so the call reads in
  seconds and retiming the play keeps the moment where it was. `render --check` lints a
  literal fraction (2026-11-13, wheel-of-fortune 07: seven of them, and a `_fill`
  helper whose five timings no call could reach).
- **Every animation WE author exposes a single `run_time` that scales the WHOLE
  animation.** Any method/closure we write that plays (scene helper, ASSET method,
  local `roll()`/`count_in()`) takes ONE `run_time` meaning the ENTIRE duration: when
  it fires several plays with holds between, compute `r = run_time / <default total>`
  once and scale EVERY sub-duration — each play AND each hold — by `r` (the scorecard
  scoring methods, `upper(run_time=1.7)` with internal `1.1·r`+`0.6·r`, are the model).
  Do NOT scale only some plays and leave holds fixed (a `fade`-only knob with a
  hardcoded `hold` does NOT scale the animation). Add a second timing knob only when a
  part genuinely needs to be independent, and say why; a knob named anything but
  `run_time` (`fade`/`dur`/`speed`/`t`) is the smell to fix.
- **NEVER BUNDLE SEVERAL INDEPENDENTLY-TUNED ANIMATIONS INTO ONE CALL OF UNLABELLED
  NUMBERS.** A helper like `_turn(k, 0.65, 0.35, 1.0, 0.3)` — type, flip, narrow and
  hops, each with its own run_time, passed positionally — leaves the user staring at
  four numbers they cannot identify without opening another file, which is exactly
  the knob they tune most. The rule above ("ONE run_time scales the WHOLE animation")
  covers ONE animation; a sequence of separately-tuned STEPS is not one animation.
  - **Write each step as its own call in the subscene body, one play each, its
    run_time inline:** `self._type(1, 0.5)`, `self._flip(1, 0.5, lag_ratio=0)`,
    `self._narrow(1, 0.5)`, `self._hops(1, 0.12)`. The body then reads as the beat's
    timeline, and a wait can go between any two steps.
  - **Two animations that genuinely start TOGETHER are one call, with KEYWORD run
    times:** `self._flip_and_narrow(1, flip_run_time=0.35, narrow_run_time=1.0)`.
    Make such parameters keyword-only (`*,`) so a positional call cannot be written.
  - **Shared helpers especially**: a scene file is where the user edits, so a shared
    asset may offer the STEPS, but the sequence of steps belongs in the scene.
  - The tell: a helper signature with two or more `*_rt` / `*_run_time` parameters,
    or a call site with more than one bare float in a row.
  - (Bit us 2026-10-07: strategy_line's `_turn` and `_win` drove scenes 13 and 14's
    turns as `_turn(1, 0.65, 0.35, 1.0, 0.3, flip_lag=0, ...)`; the user could not tell
    which number was which. Unrolled into per-step calls, and `_turn`/`_win` removed.)
- **Do NOT hide DISTINCT script beats in a `for` loop — UNROLL it, one explicit step
  per beat.** The moment iterations are different things the VOICEOVER walks through
  one at a time (three example turns, several cases), the loop's single shared
  `run_time`/`wait` can't give each beat its own timing — the timing the user re-tunes
  most. Loops are only for the lockstep case (identical steps, one continuous
  narration); otherwise write consecutive `self._step(...)` / `self.wait(...)` lines
  with per-step literals (keep SOURCED numbers referenced from their data list). Ref:
  scenes 12a, 05.
- **DISTINCT animations that land on DIFFERENT parts of the script's text must be
  SEPARATE `self.play` calls in the subscene body — NEVER bundled inside one helper.**
  Same principle as the loop rule above, one level finer: a helper that fires several
  plays back-to-back (`word+lines`, then pie A, then pie B) collapses moments the
  VOICEOVER pronounces on separate sentences into one un-seamed block, so the user can't
  drop a `self.wait()` between them or retime one independently — exactly the timing knob
  they own. So when a beat's animation maps to more than one clause/sentence of column 1
  (an "after" pie for one sentence, a "before" pie for the next; a reveal then its
  emphasis; a build then its payoff), a shared helper may only BUILD + RETURN the
  mobjects (`_build_<row>() -> handles`); the PLAYS live in the body, one per clause, each
  with its own inline `run_time`, with a natural seam between for a wait. A helper that
  BOTH builds and plays is fine ONLY when its plays are one indivisible moment on one
  clause. (Bit us on hangman scene 08 g/h: `_adjacency_row` fanned the after- and
  before-pies in one call, so the two pies — narrated as two separate sentences — couldn't
  be waited between; fixed by splitting into `_build_adjacency_row` + body plays.)
- **A DENSE, multi-phase subscene → split each phase into a private helper taking its
  `run_time`s as PARAMETERS, so the BODY reads as a timeline of `self._phase(1.0)`
  calls.** The inline-literal rule above stays the default for a SIMPLE subscene; but
  when a body grows long with `ValueTracker`/`always_redraw`/closure machinery that
  can't move to `_setup`, pull each phase into a helper (`self._gt_count_up(2.2)` /
  `self._gt_cull(1.0)` …). Each `run_time` is still a call-site literal and the method
  name labels its animation — every knob visible in one screen, the machinery hidden.
  Caveat: a BUILD-TIME pattern (adopt it writing a scene phase-by-phase) — don't
  RETROFIT it onto a working scene (phases share live state; retrofitting risks the
  render).
- **Do NOT put timing (or any tunable) on the `@subscene` signature.** Subscenes are
  invoked with NO args (`getattr(self, name)()`), so a `def beat(self, run_time=3.0)`
  is a dead, misleading knob. Put the number in the BODY; an `@subscene`'s signature is
  always just `(self)`.
- **Make every new scene fast to NAVIGATE and RE-TIME** (the user's main edit loop is
  tuning waits/run_times). On every new scene, alongside the run_time-inline rule:
  - a **`# <letter> : <one-liner>` banner above every `@subscene`** (findable by
    rendered letter; scene 04 is the reference) — fix letters when you reorder beats;
  - a **BEAT MAP in the class docstring** (one `<method> — <one-liner>` per subscene,
    in order; scenes 04/05);
  - a trailing **`# VO`** on any long `self.wait(…)` that covers a voiceover paragraph,
    so those big re-timed holds stand out from mid-beat pacing waits.
- **Apply these navigability conventions GOING FORWARD, not retroactively.** New scenes
  and any NEW code you add follow them; do NOT reformat an existing pre-convention scene
  just because you touched it (yahtzee 01–07 predate them — leave their beats unless
  asked to sweep). "Migrate on touch" = new code matches convention, not whole-file
  churn.

## Reuse over reinvention
- **Touching many call sites for ONE logical change is a SMELL — centralize, don't fan out.**
  When you catch yourself "updating every place that formats the value / draws the badge /
  computes the offset," STOP: that's duplication asking to be a single source of truth. Extract
  ONE helper (`_fmt`, `_value_label`, a builder) that every site routes through, so the next
  change to that concept is a one-line edit in one spot instead of a hunt. "I need to find every
  place X happens" is the trigger to refactor, not a checklist to grind. (Bit us on hangman
  scene 05: avg-miss formatting was scattered across ~6 callers with hand-rolled `:g`/hard-coded
  strings/per-call decimals; "2 dp everywhere" only stuck once it routed through one `_fmt`.)
  - **BEFORE adding a behavior (a cap, a format, a motion tweak) to a REPEATED operation, find
    EVERY place that does that operation — inline loops AND helpers — and if it's more than one,
    UNIFY to a single function FIRST, then add the behavior once.** The specific tell that keeps
    biting: you've ALREADY extracted a helper for the operation, yet other instances still do it
    INLINE — that's a HALF-DONE refactor, and the inline copies are exactly what a later change
    skips. Two look-alike forms of the same operation (a helper vs an inline loop) ARE the same
    operation; route both through the helper. Making the same edit in the 2nd/3rd/4th spot is not
    thoroughness — it's the signal you skipped the unify step. (Bit us on hangman scene 05: a
    "cycle at most N candidates" cap landed in the 4 inline `choose_*` cycles but skipped the
    shared `_solve_position_hits` cycle, so one beat kept cycling all of them.)
- **REUSE AUDIT before you animate/build a beat: grep how the SAME job is already done — in this
  scene AND its sibling beats — and CALL it; don't hand-roll a worse copy.** The recurring
  failure is reinventing a motion the scene already has (a reveal, a reflow, a transform,
  a label) because you didn't look. Before writing an animation: (1) name the SIBLING beat this
  one mirrors (the previous level's version, the reference scene) and the EXACT helpers/patterns
  it reuses (`_transform_move` ride-in, the `_gap_up` reflow, `_ctree`, the value-label builder);
  (2) if the pattern lives inline in a sibling and you're about to copy it, that's the signal to
  PROMOTE it to a shared helper (ask first) and have both call it. Repeated beats (a per-level
  back-up, a per-turn play-out) are the SAME operation with different handles — write the
  operation once. (Bit us on hangman scene 05: hand-rolled node-reveals, per-beat reflows, and
  the "one at a time" value handling instead of reusing the drill's ride-in / one `_gap_up` /
  one label builder — the user: "you seem to be constantly trying to reinvent things.")
- **When you MATCH a recurring element ("the same X we use elsewhere", "bring back that
  chart/board/prop"), match by MEDIUM/CONTEXT — and if it exists in SEVERAL forms, SURFACE
  them, don't grep the first title hit.** A recap chart/view/prop often appears in more than one
  style (a CHALK line-outline version on the chalkboard vs a crisp FILLED version on the brand
  bg; a greedy vs an optimal data cut) under DIFFERENT titles. "Bring it back" means the form
  from the SAME background the new scene uses, not whichever name a grep finds first — so before
  reusing, check which medium the new scene is on and which sibling instance lives there, and
  when two+ named versions exist, present the options (or ask) rather than silently pick one.
  (Bit us on hangman scene 21: a chalkboard recap chart got matched to the BRAND-bg scene 17
  title instead of the chalkboard scene 04 one — one round-trip.)
- **When a scene evolves a repeating STRUCTURE, write the RECIPE into its docstring so the
  repeats are mechanical.** A per-level back-up, a per-turn walk-through, a montage of N cases:
  once the first one or two are built and approved, record the step-by-step (which beats, which
  helpers, which convention each step obeys) in the scene docstring — so the remaining repeats
  reuse it verbatim and survive context compaction instead of being re-derived (and re-broken).
  (hangman scene 05's "BACK-UP BEAT RECIPE" is the reference.)
- **When a shared asset ALMOST fits but is missing something, IMPROVE THE ASSET — do
  NOT hand-roll your own version.** This is the DEFAULT, and the single most important
  rule here: if `get_histogram` / a scorecard / a card / any `bpkfigures` helper can't do
  what a scene needs (a dark-theme colour, a written-font label, a categorical/sorted
  mode, a new entrance), the fix is to EXTEND the shared helper so it can — not to build a
  parallel local copy that drifts. Preserve backwards compatibility to whatever degree
  possible (add an OPTIONAL param defaulting to today's behaviour, so existing callers are
  byte-identical), and prefer an additive change. A backwards-compatible ADDITION you can
  just make (and mention at handoff); a change that alters existing behaviour/output or
  can't stay backwards-compatible still gets flagged first (§ "ASK before editing
  bpkfigures/"). Reaching for a local hand-rolled variant because the shared asset "doesn't
  quite do it" is the exact move that produced hangman scene 04's private `_vbars`/
  `_avg_chart` bar charts (and nearly a third copy in scene 03) — improving the shared bar
  chart was the right move all along. Corollary: don't MISUSE a near-neighbour asset to
  dodge the work either (a categorical bar chart is not a `get_histogram`); if the honest
  home doesn't exist yet, build/extend it, don't force-fit.
- **The convention-check is NOT a new-scene gate — it fires on every EDIT too, and the
  tripwire is INVENTING A VALUE.** The new-scene PREFLIGHT styling pass applies identically
  when you ADD an element while editing: **the moment you type a NEW literal/constant — a
  colour/hex, opacity, font size, run_time feel, positioned number — STOP and grep the
  scene (then siblings) for how that KIND of element is already rendered, and match it.** A
  fresh `X = <value>` is almost never right when the scene renders that element one grep
  away (e.g. a one-off `ZERO_COLOR = GREY` for a "0" already drawn in its tier colour) —
  reusing the STRUCTURE but hand-picking the VALUE is the same miss; the value is part of
  the convention. Can't find a precedent? ASK before inventing. And when a search concludes
  "the convention is X," check X predates your own edits — code you just wrote is not a
  precedent.
- **NEVER INVENT A CONVENTION MID-VIDEO — the precedent for a recurring element is what
  the EARLIER SCENES of this video actually do, looked up, not what seems reasonable.**
  Titles, subtitles, labels, entrances and exits recur in almost every video, so by
  scene 5 each one already HAS a convention. Before building one, find it: grep this
  video's scenes for the same kind of element and read the `self.play` that brings it
  on, not just its construction — its look and its motion are both the convention.
  Then, in order: follow it; if this video has no instance yet, follow the previous
  video's; if neither has one, ASK. Three sources are NOT precedents: an EXAMPLE inside
  a rule in this file (it illustrates the rule, it is not a house style), code you
  wrote this session, and what manim's docs show. Sourcing half an element — the size
  and colour from a sibling, the motion from memory — is the same failure.
  (Bit us on wordle 13, 2026-09-30: the title's font and colour came from 08, but its
  entrance, `FadeIn(title, shift=DOWN * 0.2)`, was copied from the example that used to
  sit in the text-entrance rule above. No scene in the video does that; every title
  there is a plain `FadeIn` played with its content. The reuse map sourced the title's
  look and listed no entrance at all, so nothing forced the search.)
- **AN EDIT THAT CHANGES A RECURRING ACTION GETS A WRITTEN PRECEDENT LINE FIRST, in the
  reply, before the edit.** A recurring action is anything the video does in more than one
  scene: in a game video, a piece taken off the board or wheel, a spin, a call, a solve, a
  bubble, a card or token spent; generally, an entrance, an exit, a swap, a fill. Before
  editing how one scene does it, write one line naming where else it happens and how it
  is done there, and which of those the edit follows, e.g. "Wedge to the corner: 01, 02c,
  13 keep the money wedge on the wheel; 09, 12, 18 hide the piece; the $500 is money, so
  it stays." The line is the check made visible: if it is missing, the user can see the
  check was skipped.
  - **This binds hardest on a request that sounds LOCAL** ("move X to the bottom left"):
    those read as a one-beat change, which is exactly why the "how is this done
    elsewhere?" question never gets asked. The other rules here fire on a NEW value or
    entrance; this one fires on CHANGING behaviour, which looks like inventing nothing.
- **DELETING CODE WHOSE COMMENT EXPLAINS IT IS A STOP.** Before removing working code that
  says why it is there, say in the reply why that reason no longer holds. If it still
  holds, the edit has to keep the behaviour, not drop it.
  - (Both bit us on wheel-of-fortune 17a, 2026-11-14: asked to send the $500 under the
    Wild Card to the bottom left too, the agent replaced the code that kept the $500 on
    the wheel, whose comment said so, and hid the whole space, so the $500 vanished.
    Every other scene keeps a money wedge on the wheel and sends a copy. The frame it
    checked showed the empty slot; it looked only at where the pieces arrived. **Check
    what an edit leaves behind as well as what it adds.**)
- Read the existing assets and the video's gameplay REFERENCE scene (its CLAUDE.md's named
  canonical example) BEFORE building a gameplay-style beat. Use the existing helpers.
- **A recurring ENTRANCE/EXIT/emphasis motion is an asset — grep the other SCENES
  (not just the asset) before hand-rolling one; a reusable primitive may live in a
  scene, not the asset.** Bringing a shared prop on screen (the scorecard, a card, a
  board), flashing a cell, filling a box, a dice keep/reroll: before you write the
  animation inline, grep the other scenes for how they do it. If it's already
  consistent, call the same thing; if several scenes each reinvent it — or the
  primitive is buried as a scene-private helper another scene would want — PROMOTE it
  to a shared method (with the convention documented), flag it, and use it everywhere,
  so the next scene can find it. Concretely: the scorecard entrance was hand-written
  three different ways until it became `Scorecard.slide_in`; the demo-fill flash is
  `Scorecard.flash_rows`. Hand-rolling a motion an asset/scene already does — "it's
  just a FadeIn" — is the thought that produces four different entrances, and itself
  the red flag that a shared primitive is missing.
  - **TRIP-WIRE — before you type `FadeIn`/`Write`/`Create`/`LaggedStart`/`GrowFrom`/a
    `.scale()` transition to bring an element ON or OFF screen, STOP and ask "does this
    ELEMENT already appear in another scene?"** A titled view (a heatmap/plot + its
    title), a board, a card, a prop, a tier list — if it (or its kind) shows up
    elsewhere, it almost certainly has an ESTABLISHED entrance; find it and call it. Do
    NOT reason about which primitive "looks right" until you've looked. If the motion is
    trapped in a BASE CLASS or a sibling scene (so your scene can't call it), that is NOT
    licence to hand-roll — PROMOTE it to a shared helper (ASK first) and call it from
    both. (Bit us on hangman 16: the position-frequency view's row-by-row rise + its
    title FadeIn live in `tier_letter_scene`; scene 16 isn't a subclass, so instead of
    extracting them to a shared `views.py` and reusing, a `Write(title)` + ad-hoc
    `LaggedStart(FadeIn…)` got invented — twice. The fix was `assets/views.py`
    (`rise`/`view_title`), used by both.) The reuse map (preflight item 5) must name the
    SOURCE method for every entrance/exit, grep-verified — an entrance you can't name a
    source for is a HARD STOP.
- **The extraction TRIGGER is duplication across the SECOND scene — not "several," not
  "someday."** The moment a prop/layout/motion that already lives inline in one scene is
  needed by a second, EXTRACT it to a shared asset (ASK first for the shared change) and
  have both use it — don't inline a second copy. Leaving it duplicated is what makes the
  NEXT reinvention easy: when reuse means "copy another scene's constants by hand," a
  fresh hand-rolled variant is the path of least resistance, so the duplication silently
  breeds a third divergent copy. Make reuse a one-line import and reinvention stops being
  the easy option. (Bit us: the hangman board lived inline in 02 AND 94; a third scene
  invented its own layout instead — the fix was extracting `assets/game_board.py` and
  migrating all three, which should have happened when the 2nd scene needed it.)
- **Read assets to CALL them, not just to imitate their look.** The reference scene shows
  *which methods do the work*: a keep/reroll beat IS `DiceBoard.keep` + `roll_rest`, not
  hand-placed coordinates. Before a gameplay beat, name the exact asset method each sub-beat
  calls and trace the dice/card state through it (which boxes open, where each die sits).
  Re-deriving something an asset provides — copying its *look* instead of calling it — is
  how reinvention and wrong-box/wrong-dice mistakes sneak in.
- **Don't override a helper's default args** unless asked or genuinely required
  — defaults are deliberate and shared. If a layout seems to "need" a non-default
  value, the layout is probably wrong; fix the layout.
- **AN ESTABLISHED PROCEDURE IS THE SPEC — do not change how we already do something
  without consulting first, and that includes BEHAVIOUR, not just constants.** If this
  repo already does a job a particular way — what a run PRINTS and how often, what it
  SAVES and where, when it REFUSES, the shape of a command, a naming scheme, a report
  format, a cadence — that way IS the convention until the user changes it. Deviating is
  the same silent override as ignoring an instruction (§ Following instructions), and it
  is worse when it is invisible: a summarised printout, a quieter log, a renamed column,
  a different default all look like the thing they replaced. So: match the established
  behaviour exactly, and if you believe a change is an improvement, FLAG IT AND ASK — one
  sentence, before building on it. **The printout is the PRODUCT, not decoration**: the
  user watches these runs, and a line per event is often the whole reason a tool is worth
  running attached. (Bit us 2026-09-10: a new race summarised "OUT 2342 openers" where the
  established race prints every elimination as it happens — never asked for, never
  flagged, and only caught because the user noticed the lines were missing.)
- **A SECOND IMPLEMENTATION OF SOMETHING WE ALREADY DO IS THE DEFAULT MISTAKE, NOT THE
  DEFAULT MOVE — REUSE THE CODE.** When a job already has a tool here (a race, a sweep, a
  cascade, a report, an entrance), the deliverable is THAT TOOL doing the new job, not a
  sibling of it. "It is a different game / a different objective / a different scene" is
  exactly how the first one got written too, and every copy is a place a later fix reaches
  only one of — which is how the same bug gets fixed three times and still ships. Sharing
  only the "hard part" is not enough: the loop, the printing and the file handling drift
  just as fast as the maths. If the existing tool genuinely cannot serve the new caller,
  say precisely WHAT it cannot do and propose the split BEFORE building — never discover
  it afterwards by handing over a second file. **The user has been bitten by this many
  times and it is a standing instruction, not a preference.**
- **When you PORT or ADAPT reference code, carry its constants/defaults over
  VERBATIM — a changed value must be FLAGGED, never silent.** Copying a
  solver/helper/scene from another video (or an earlier file) means its literals —
  heartbeat intervals, tolerances, thresholds, run_times, default args — come across
  UNCHANGED unless the user asked or the new context genuinely forces it (and then
  you SAY SO, at handoff). Do NOT "improve," round, or re-pick a value in passing;
  the source's value IS the spec, same as a user-named one. If you think a different
  value is better, FLAG IT AND ASK — don't substitute. And on handoff of ported code,
  explicitly LIST any value that differs from the source and why, so a silent drift
  becomes visible in review instead of buried. (Bit us: porting hangman's winprob,
  the 60s heartbeat was silently changed to 30s, and a since-removed `eps` was
  carried back in — both unflagged.) Same silently-overriding failure the §Following
  instructions rule names, applied to adapted code.
- Measure real mobject geometry (edges/centers) when placement matters; don't
  approximate positions. For NUMBERS, the bar is even higher: don't guess AND don't
  compute them yourself — SOURCE every displayed value from the user's pipeline, or
  stub-and-flag it. See "The numbers are the product — never invent a calculation".

## Release day — the moment the user gives a release time, SCHEDULE IT
A video's description links its website page and its GitHub repo, and both only work
once the video is public. For Wordle (2026-10-11) neither was done, viewers reported
broken links, and an earlier promise in chat to "have the website go live with the
video" had nothing behind it. The analytics job `bpka release` now does both, but it
has NO standing schedule (the user's call, 2026-10-12): it runs at the times the user
gives. So:
- **When the user states a release date and time, in ANY conversation, schedule it IN
  THAT TURN** — `bash schedule-release.sh "YYYY-MM-DD HH:MM" <IANA zone>` in the analytics
  repo on the machine with gcloud (see the private notes). It runs the job once
  immediately to prove the token works, then adds triggers AT the release time and at
  +2, +10 and +30 minutes (retries, since the job does nothing until YouTube shows the
  video public; the user, 2026-12-10, wanted the links live with the video).
  **Show the user the trigger table it prints** — that table, not a sentence saying it
  is done, is the confirmation. Ask the time zone if it is not stated; never assume one.
- **Work out the sponsor YOURSELF — do not ask.** The scheduling agent is the LLM in this
  loop (the release job itself is a plain script and cannot tell a sponsor link from a
  source link), and the sponsor read is in the video's own script/description. Add its
  domain to `website/data/sponsors.json` if absent (commit + push) and SAY which domain
  you added. Sponsor links stay off topic pages (the user's call, 2026-10-12).
- **The bonus video goes live AT THE SAME TIME as the main video** (the user's rule), so
  one scheduling turn covers both. The pairing is known, not inferred: the bonus video is
  the one built in that video's `bonus/` tree. Bonus videos appear on the website ONLY
  on their main video's page (no page or listing of their own); where its button points
  once bonus videos are on YouTube is UNDECIDED — raise it at the first such release.
- **A changed time is a re-run with the new time**; delete the old triggers
  (`gcloud scheduler jobs delete <name>`) so the job does not also fire at the old one.
- **After the release time, verify**: the `/videos/<slug>/` page and every GitHub link in
  the description return 200. Report what you checked.
- **The description must contain the `ballparkfigur.es/videos/<slug>/` URL** — it is the
  job's trigger (see `PUBLISHING.md` step 6). No URL, no page.
- **Never answer a release-time message with a promise.** If scheduling fails, say so
  and why, then and there.

## Bonus graphics (`<video>/bonus/`) — one-off stills, no script
Each video has a second, scriptless animations tree for its lower-production BONUS
(Patreon) video. The user asks in chat ("make a graphic of a table of X") and the
graphic goes straight into DaVinci.
- **The bonus videos are moving to a SECOND YouTube channel, "Insignificant Figures"
  (`@ISCFigures`)**
  (the user's plan, 2026-10-12). It is "probably basically" the bonus channel, but may
  also carry videos on other topics, so a bonus video and an Insignificant Figures
  video are not guaranteed to be the same thing. A main video's bonus video SHARES the
  main video's styling (palette, `FONT`, props). Its THUMBNAIL (the user, 2026-12-06):
  a frame of the user from the bonus footage, full frame, the main thumbnail WITHOUT its
  logo at a third of the frame's width in the top-right corner (no border), and the
  Insignificant Figures logo top left: `bpkfigures.bonus_thumbnail.bonus_thumbnail`, in
  the bonus tree's `scenes/99thumbnails.py`; the frame is picked from
  `bonus_thumbnail.contact_sheet` (wheel-of-fortune is the reference). Its logo is a flat, top-down version of the Ballpark Figures
  donut, `insignificant_logo.py` beside `logo.py` in the umbrella's **`logos/`** folder
  (2026-12-28; it was the umbrella root), importing every colour and dimension from
  `logo.py`. **The finished PNGs of both logos are COMMITTED in `logos/png/`**
  (`logo.png`, `logo_navy.png`, `insignificant_logo.png`, `insignificant_logo_navy.png`, and
  the `_navy_black_net` versions); `logos/README.md` says how to re-render them.
  `logos/old_logo.png` is the RETIRED all-navy logo, not "the old one".
- **The bonus video is RECORDED SEGMENTS plus those stills — no voiceover-driven
  animation.** Segments live in `bonus/footage/`, named so that NAME ORDER IS PLAY
  ORDER (`A_intro.mov`, `B_wordle.mov`, ...); the clips are gitignored, only the
  README is tracked. `python -m bpkfigures.footage bonus --timeline` (from the video
  root) imports them into the `Footage` bin of `<Video> Bonus` and appends any not yet
  placed to the end of the timeline, in order. Re-running imports only new clips and
  never moves or re-trims a placed one. It refuses with another project open unless
  given `--switch`, which saves and reopens the user's project like `render --switch`.
  The same tool does `animations` (the main video's `footage/`).
- **`<Video> Bonus` is a project from the same template as the main video**
  (`dotclaude/resolve/TEMPLATE-60fps.drp`: track layout, Music faders, Voice gate), so
  a talking-head segment dropped on V1 sends its audio to A1 Voice exactly as in the
  main edit. The per-project hand steps in `PUBLISHING.md` (the Dialogue Leveler on
  Voice) apply to it too.
- **A bonus still copies the MAIN VIDEO's own version of that kind of element —
  find it in `animations/scenes/` and name it in the bonus file's REUSE MAP before
  building the first one.** The bonus video is the main video's LOOK (its
  background, its titles, its tables), not a fresh design. The bonus tree imports
  the main video's config, but that carries colours and helpers, not what the
  scenes DO with them, so "the base class's background" or "the bpkfigures helper"
  is not a precedent when the video has its own version: a `get_table` cream card
  is wrong in a video whose tables are hand-laid on navy. Once a kind is mapped,
  every later still of it follows the map; if its main-video version lives inline in
  scenes, collect it into an asset both can call rather than copying constants.
  (Bit us 2026-10-10: the first wordle bonus title card came out on the cyan base
  and the first table on a cream card, though the main video is navy with its own
  table style — each because the helper was checked and the video was not.)
- **One graphic = one `@still` method in `bonus/scenes/01bonus.py`**, appended as
  the next letter with a beat-map line in the docstring. A graphic that genuinely
  needs motion is a normal `@subscene` in the same file. There is no `Script.md`, so
  the column-2 rules do not apply; the request in chat is the spec.
- **Render it from `bonus/scenes/` with `render 01<letter> --stills --no-sound`.**
  `--stills` on a `@still` copies the PNG to `<repo>/edit_clips_bonus/` and imports it
  into the **`Bonus`** bin of the open DaVinci project; a re-render refreshes it in
  place, timeline copies included. That re-render is the deliverable, so the agent
  runs it (it is a render, not a computation).
- **A clip only ever goes into ITS OWN DaVinci project.** `render` knows which
  project each tree belongs in — the repo name in PascalCase (`Wordle`), plus
  ` Bonus` for the bonus tree (`Wordle Bonus`), or the name in `<tree>/davinci_project`
  if that file exists. If another project is open, the file is staged and QUEUED
  (`<staging dir>/.pending.json`), not imported. The queue empties itself on the next
  `--stills` render with that project open, or on `render --pending` (any dir in the
  repo), which also lists what still waits. `--stills --switch` instead opens the
  clip's project, imports, and reopens the original, SAVING both. Whether that
  round-trip clears DaVinci's undo history is UNVERIFIED (the API cannot test it),
  so `--switch` stays opt-in. This applies to the main video too. `/new-video` creates both projects; `dotclaude/resolve/new_project.py
  "<Name> Bonus" <repo> 60 --return` creates one for an existing video, saving and
  reopening whatever was open.
- **A bonus project is edited with stills 2 s long by default, a main video with 5 s**
  (the user's call, 2026-11-19; Wordle's bonus title cards all ran ~2.07 s). Resolve
  keeps that default ("Standard still duration") as ONE user preference for every
  project, read at launch, so `render --stills` and `render --pending` check it against
  the open project's tree (`davinci.ensure_still_duration`, `STILL_SECONDS`): if it is
  wrong they SAVE the project, quit Resolve, change it, relaunch and reopen the project,
  then import. With Resolve's scripting not answering it is left alone (it cannot save
  first) and the run says so. Any tree other than `animations/` gets 2 s.
- **The bonus tree never touches the main video's staging.** `render` derives the
  staging dir and bin from the tree it runs in (`animations/` keeps `edit_clips/` and
  per-scene bins), and DaVinci clip matching is scoped to the staging dir, so a bonus
  `01a` and the main `01a` are never confused.
- **`bonus/config.py` re-exports the main `animations/config.py`** and puts
  `animations/` on the path, so main colours, base scenes and `assets/` all work;
  it also exports `get_table`.
- **The numbers rule applies in full**: every value is read from the pipeline's
  committed files, never typed in.
- New videos get the tree from `/new-video`; an older one gets it from
  `dotclaude/add-bonus.sh <video-dir>` (idempotent, never overwrites).

## Scripting the user's open DaVinci project (agent)
Ad-hoc scripts against the LIVE project (`bpkfigures.davinci`: importing music,
repointing clips, reading the timeline) act on the edit the user is working in, while
they are working in it. Treat each one as touching their session, not as a free query.
- **Few connections: batch the work into ONE script per task.** Every call opens a new
  scripting connection to Resolve. Do not check something, act, and re-check in three
  separate calls, and do not poll. Read what the task needs, act, and verify, in one
  script. (2026-10-08: dozens of separate connections across an evening of music
  work, in a Resolve session open 3.5 days, ended with its main thread pegged at 100%
  while idle and playback stuttering everywhere; a restart fixed it. The connections are
  a suspected contributor, NOT a proven cause; the media swaps below are the other.)
- **Do not swap media under a clip that is on the timeline.** `ReplaceClip` RESETS each
  timeline instance's trims: a trimmed clip went back to the start of its source and,
  after further swaps, stretched to the full file. Before any swap, read the clip's
  timeline instances; if any is trimmed, swap only after telling the user, and record
  its in/out first so it can be restored by hand (the API cannot set trims).
- **Never delete a placed clip to re-place it by script; a swap is the user's F11.**
  The API has no Replace edit, and a still it places is always the project's default
  still length (5 s), whatever length is asked for. So a delete-and-append "swap" loses
  the clip's timing and cannot restore it. Offer the F11 Replace edit (PUBLISHING.md),
  or ask before any script removes something from a timeline. (Bit us 2026-12-06: the
  agent swapped wheel-of-fortune's 9.22 s QR filler for Displate's code by script on
  both timelines; both came back 5 s long and had to be dragged out by hand.)
- **A replacement file gets a NEW filename, never an old one's.** Resolve caches media
  by PATH: when `GameShow.mp3` held three different tracks in one evening, it kept
  playing an earlier track's audio and showing its waveform. A new path forces a fresh
  read. The same goes for forcing a re-read by swapping away and back: it works, but it
  is two more swaps under any timeline instance.
- **After a batch of renames or swaps, suggest the user restart Resolve** (save, Cmd+Q,
  reopen). It clears stale caches and whatever the session has accumulated, and it is
  the cheap fix for sudden playback trouble.
- **A tool call the user interrupts may already have run.** Check the result (git log,
  the project state) before reporting what did or did not happen.

## Rendering — use the `render` script (`bpkfigures/render.py`)
- **Render with `bpkfigures/render`, NOT hand-rolled `manim`.** Single render path for
  user + agent (the old `manim()` zsh override is gone); run from the `scenes/` dir.
- **The agent ALWAYS passes `--no-sound`.** The 'render finished' chime signals the
  USER's OWN renders, so the agent must never trigger it — append `--no-sound` to every
  `render` invocation (it's a no-op for `--check`/`--state`/`--extract` too, so just
  always include it). A bare `render …` without the flag is the user's; the agent's is
  `render … --no-sound`.
- **Invoke it as BARE `render …` (the shell alias), NOT the `.venv/bin/python -m
  bpkfigures.render` fallback.** Bare `render` auto-approves (allowlist `render *`); the
  fallback needs the space-containing repo path QUOTED, and the quote breaks the allowlist
  glob so it PROMPTS. `cd` to `scenes/` in its OWN call, then `render …` standalone (a `cd
  && render` chain trips the cd-guard). Fall back to venv-python only if bare `render` fails.
- `render 01g` → subscene g (cleans stale, names `01g_<name>.mp4`). Quality defaults to
  HIGH; `--fast` is a quick `-ql` check and `--very-fast` is 3fps @ 256×144. `render
  01g 01h 01i` → several in sequence; `render 01` → full scene. `--recompute` ignores the
  snapshot cache.
- **Subscene letters go PAST `z`, so a scene is never limited to 26 subscenes:** after
  `a`..`z` come `za`..`zz`, then `zza`..`zzz`, and so on (`resolve.py`
  `index_to_label`). The 27th subscene is `za`, the 52nd `zz`, the 53rd `zza`.
  Each tier adds one leading `z`, so labels still sort in order in a file listing and
  in DaVinci, where `aa` would sort before `b`. Address them like any other subscene
  (`render 06zc`, `render 06za-`). Banner comments use the label too
  (`# za : ...`). yahtzee scene 06 runs to `zl`. **Do not split a scene into several
  files just to stay under 26.**
- **The agent DEFAULTS to `--very-fast`; escalate to `--fast` ONLY when a check needs
  detail.** Most agent checks are GROSS (did it render, is X present, is the bg navy vs
  light-blue, coarse layout) and 144p answers them — faster wall-clock (big on the heavy
  tree scenes) AND far fewer image tokens when you READ the PNG. Reach for `--fast` only
  when the check genuinely needs pixels: glyph legibility, a subtle artifact the user
  flagged, fine spacing. **A TEXT wrap/clip/overflow anomaly IS a legibility check —
  verify it at `--fast`, NEVER `--very-fast`: at 144p a one-line title reads as two and a
  wrapped one reads as "tiny", so `--very-fast` will MISDIAGNOSE it and send you patching
  the wrong thing** (bit us on scene 22's titles — several wrong workarounds off 144p
  frames before a `--fast` render + reading the manim source showed the real cause). And
  remember: motion/feel is the USER's call (stills can't judge
  it), and precise spatial facts come from MEASURED coordinates (`get_left/right/center`
  via a print), not squinting at pixels — so the render is usually just gross confirmation,
  which `--very-fast` covers. Note `--very-fast` at 3fps snaps `--frames T` to the nearest
  ~0.33s frame (coarser sampling; fine for gross checks).
- `render 01g --frames "1.0,2.0,-0.3"` renders THEN extracts those PNG frames (negative =
  seconds-from-end) beside the mp4 and prints paths (`--frames N` = N evenly spaced). Add
  `--extract` to pull frames from the ALREADY-rendered mp4 with NO re-render — then READ the
  PNGs; never hand-roll `ffmpeg` chains.
- **`render 01d --stills` is THE way a subscene reaches the edit — it SUPERSEDES
  `--padded`, which is legacy and should not be offered as the editing aid.** It stages
  into a flat gitignored `edit_clips/` at the repo root: the subscene's animation clip
  **trimmed of the 1s framework hold at each end** (a frame-exact re-encode, CRF 12, of
  the render's copy; the render itself keeps its holds) — except that a sound still
  ringing when the animation ends RINGS OUT: the clip holds its last frame until the
  sound drops below −60 dBFS, never past the render's end + a **leading still** PNG of its first held
  frame, and for the scene's LAST subscene a **closing still** under the next letter.
  Names sort into timeline order in DaVinci, which puts `_` before `.`
  (`NNa_<m>_still`, `NNa_<m>`, `NNb_<m>_still`, `NNb_<m>`, …, `NN<next>_scene_end_still`);
  `render._still_files` is the one place the scheme is stated. Same targeting as any other
  render, ranges included (`render 04d- --stills`), and it composes with `--extract` (stage
  an already-rendered mp4, no re-render). **With Resolve open it also INGESTS each file
  into the Media Pool** (per-scene bin), importing a new one and **refreshing an existing
  one in place — which updates timeline instances too**, so re-rendering a subscene swaps
  it into the cut automatically; matched by `(scene, @subscene method)`, so re-lettering is
  handled. Placement on the timeline stays manual. **A clip whose subscene no longer
  exists (renamed, merged, removed) is DELETED from the media pool when its scene is
  next staged** — unless a timeline still uses it, which is only reported, since
  deleting it would pull it out of the edit. Powered by `bpkfigures/davinci.py`;
  full workflow in `PUBLISHING.md`. See the SPEED-vs-DWELL rule under § Scene structure for
  why the stills are the pacing.
- `render 01 sub --padded` (LEGACY, superseded by `--stills`) writes, beside each mp4, a
  copy with its first/last frame frozen at head/tail (default 10s/side, `--padded 3` = 3s)
  into `padded_videos/`. Still works; don't reach for it or suggest it for new work.
- **`render 99a` renders a STATIC thumbnail automatically** — scene `99` is the reserved
  slot, so any `99*` target passes manim `-s -qk` (4K) with NO flag (the ONE path for
  thumbnails; don't hand-roll `manim -s -qk`). `--fast` gives a quick low-res PNG; the 4K
  PNG is the upload asset (let YouTube do the single compression pass). `--thumb` forces a
  still for a NON-99 scene. Two behaviours: **per-resolution subfolder**
  (`media/images/<scene>/2160p/`, `…/480p/`) so a `--fast` test can't overwrite the 4K
  asset; **change-detection on `render 99 all`** — only thumbnails whose code/reachable
  helpers changed re-render (keyed in a gitignored `.render_keys.json`; `--recompute` forces
  a rebuild).
- **An UNCHANGED video subscene is SKIPPED, not re-rendered** (added 2026-10-05; until then
  only thumbnails skipped, so `render 01 … 24 sub --stills` re-rendered the whole video every
  time). Each clip's key, in `media/videos/<scene>/.render_keys.json`, is the snapshot
  prefix-key's terms for subscenes `a..itself` (the project code the scene imports + the
  scene digest), plus the quality, `--no-sfx`, the sound effects the clip names, and the
  CONTENTS OF THE FILES ITS SUBSCENES READ (below). A match whose recorded mp4 is
  still there prints `unchanged — skipped`; with `--stills` it is re-staged only if
  `edit_clips/` is stale and imported only if the pool lacks it (never refreshed — the bytes
  did not change). `NN all` also skips the stitch when no subscene re-rendered.
  - **EARLY CUTOFF (2026-11-14): a change that leaves a beat's END STATE as it was does
    not re-render the beats after it.** The manim child (`subscene_inputs`) records, as
    each subscene returns, a fingerprint of the scene's state by VALUE (`state_hash`:
    every point, colour and attribute, sets sorted; not a pickle, whose set order follows
    memory addresses) and the CHAIN KEY it was produced under: its own code, the files it
    read, and the state it started from. A clip's key is then that chain key (plus
    quality and sounds), not the code of every beat before it. `render` trusts a recorded
    state only if its chain matches the one it computes now from the first beat on
    (`trusted_chain`), and re-checks the scene's later targets after each render, so a
    later beat is skipped only if the state it starts from really is unchanged. Measured
    on wheel-of-fortune 17: a wait changed in 17b re-rendered 17b alone; an attribute
    added at 17b's end re-rendered 17b-l.
    - **The code fingerprint is computed in `render` and handed to the child**
      (`BPK_OWN_CODES`): computed inside manim, the same code fingerprinted differently.
      Two fields hold memory addresses or cache paths and are left out of the state
      (`_NOT_STATE`: manim's `original_id`, a Text's `file_name`); a new such field shows
      up as a chain that never matches (fails safe: it re-renders). `BPK_STATE_DEBUG=<file>`
      dumps per-attribute fingerprints to find one.
    - **A key recorded the old way is still accepted** (and upgraded), so the switch
      re-rendered nothing. A scene's chain starts once every beat has run under it:
      `render NN<last> --recompute` replays them all in one process.
    - **Snapshots are still keyed on the prefix code**, so a skipped beat's snapshot goes
      stale: rendering a LATER beat replays from the nearest valid snapshot (fast, nothing
      drawn), not a re-render.
  - **Same blind spots as the snapshot cache, plus one:** a CLASS attribute read via
    `self.X`, and a scene that opens a file OUTSIDE `assets/` directly (e.g. a CSV under
    `math/`). After changing either, use `--recompute`, which renders regardless and still
    records the new key.
  - **A changed file re-renders only the clips that read it** (2026-11-09,
    `bpkfigures/subscene_inputs.py`). `render` starts manim through that module, which
    records the non-code files each subscene (and `setup_scene`) OPENS while it runs, with
    their md5s, in `cache/snapshots/<Scene>_inputs.json`; a clip's key covers those of
    setup + `a..itself`. A cache read at IMPORT (`DATA = load()`) is not recorded: it
    reaches a beat only through a constant, and the digest already hashes the value of
    each constant a beat reads, beat by beat. So regenerating 07's strategy cache re-keys
    only the beats that read it (07j-x), not the whole video.
  - **Until 2026-11-09 the key hashed EVERY file under `assets/` for every clip**, so
    regenerating ONE cache (a one-word label) re-rendered every scene of the video. A clip
    whose subscenes have no record yet (not run since) still uses that whole-folder hash,
    so the records fill in as scenes render; an entry recorded under the old key is
    accepted, and upgraded, while `assets/` is unchanged.
  - **A changed file also drops the snapshots it made stale**: before each render,
    `render` deletes the snapshots from the first subscene whose recorded reads no longer
    match the files on disk (a changed image used to leave every later snapshot showing
    the old one).
  - **The recorder must stay OUT of anything a scene imports.** The keys hash the code a
    scene reaches, and every scene reaches `BpkScene.construct` and the snapshot methods
    in `scene.py`: an edit there re-keys every clip and every snapshot of every video.
    (The first version of this fix lived in `scene.py` and did exactly that.)
  - `@still` images other than thumbnails are not covered; they are cheap.
- **manim's audio leftovers are deleted after each render.** `combine_to_movie` writes
  `<clip>.wav` and `<clip>.aac` beside the mp4, muxes them in, and leaves them there —
  254 KB each, often bigger than the clip. Since `media/videos/<scene>/<res>/` is the
  folder you click through to WATCH renders, a stray file per sounded clip doubles what
  is in it. `_drop_audio_intermediates` removes only extensions manim writes, only a
  stem matching that clip, only in its own directory. Older folders keep their strays
  until re-rendered.
- **A sounded render's audio is re-encoded to MP3, and that is deliberate** —
  **VSCode's video preview is a Chromium webview whose Electron build has NO AAC
  DECODER**, so an ordinary H.264+AAC clip shows picture and plays SILENCE there.
  Clicking a clip in the explorer is how these get watched, so an AAC render makes
  iterating on sound impossible. MEASURED 2026-09-18 by A/B on one clip: MP3 plays,
  AAC does not, and nothing else about the file was wrong (faststart, dispositions,
  start times and codec profile were all checked and normal). `_previewable_audio`
  stream-COPIES the video and only re-encodes the audio, DaVinci reads MP3-in-mp4,
  and these mp4s are intermediates for the edit rather than deliverables. **A SILENT
  clip is left completely alone**, so a video using no sound effects still produces
  byte-identical output.
- **`--play` opens the finished video when the run ends** — the way to WATCH a render,
  and the only practical way to check sound (otherwise you dig out
  `media/videos/<scene>/<res>/<name>.mp4` by hand every time). It opens the LAST
  target, so `render NN all --play` shows the whole stitched scene rather than nine
  windows, and `render NNc --play` shows that clip. It prints whether the file carries
  audio, which is what separates "the render is silent" from "my player is muted".
- `render 01h --state` (no render) prints the mobjects on screen at subscene h's START —
  reason about starting state cheaply.
- **`render` takes a per-scene lockfile**, so a SECOND render of the same scene while one
  runs is REFUSED (concurrent manim runs corrupt the cache); a stale lock from a dead
  process is auto-taken-over. `--check`/`--state`/`--extract` don't lock.
- **On a REFUSED render (lock held): ALWAYS kill the pid the refuse message names, then
  re-render. NEVER wait, and NEVER set up a monitor/`until` loop on the lock.** The user
  prefers you halt their render over waiting — waiting (or worse, building a background
  wait-for-the-lock monitor) is the wrong reflex, full stop. The refuse message names the
  live pid (also in `cache/locks/render-<NN>.lock`); `kill <pid>` (now allowlisted —
  `Bash(kill *)`, no longer prompts), then render. Safe for thumbnails/independent renders;
  for a long scene render a mid-render kill only costs that subscene's snapshot (rebuilt
  next time). Corollary: don't `grep` away the "refusing…" line — surface it so you SEE the
  conflict and kill, instead of stumbling into a silent wait. (Bit us 2026-08-07: twice set
  up an `until [ ! -f …lock ]` wait instead of killing.)
- **Use a PLAIN `kill <pid>` (SIGTERM) — NOT `kill -9`.** `render.py` now forwards SIGTERM/
  SIGINT to the manim child it spawns, so a plain `kill` of the pid the refuse message names
  stops the WHOLE render (wrapper + manim). `kill -9` bypasses that handler and re-ORPHANS
  the manim child (it keeps rendering, ppid→1, writing the media dir → concurrency/corruption
  if you then start your own render). If you ever DID orphan a manim child, find it with
  `ps -Ao pid,ppid,command | grep manim` and `kill` that pid directly, then `--recompute` the
  next render. (Bit us 2026-08-07: `kill <render-pid>` before this fix left the manim child
  running.)
- **NEVER `rm`/delete a lock file — to take over, KILL THE PID the refuse message names,
  full stop.** The lock is an ACTIVE mutex held by a LIVE process, not stale detritus; the
  render script AUTO-TAKES-OVER a lock whose holder is dead, so killing the holder is
  sufficient AND complete — the file cleans itself up. Manually `rm`-ing
  `cache/locks/render-<NN>.lock` bypasses the mutex and lets TWO renders run the same scene
  CONCURRENTLY, which is the exact cache-corruption the lock prevents. "Free the lock" ≡
  "kill its holder", NEVER "delete the file". If a render then seems refused by a truly dead
  lock, kill nothing and just re-run — the auto-takeover handles it. (Bit us 2026-08-07: an
  `rm -f` of the lock ran the agent's render on top of the user's, orphaning the user's
  manim child and risking cache corruption — recover with `--recompute`.)
- **`InvalidDataError` at the concat step = a CORRUPT PARTIAL MOVIE FILE from an interrupted
  render — find + delete it, it's NOT a scene bug.** A killed/crashed render truncates the
  partial it was mid-writing (no `moov` atom), and manim REUSES partials by hash — so a LATER
  render of ANY subscene whose concat list includes that partial fails at the ffmpeg combine
  with `InvalidDataError: Invalid data found`. The traceback points at manim's
  `combine_to_movie`, not your code, which is the tell. Fix: open the scene's
  `media/videos/<scene>/<res>/partial_movie_files/<Scene>/partial_movie_file_list.txt`,
  `ffprobe` each listed file (the corrupt one errors `moov atom not found`), delete THAT
  file, and re-render (manim regenerates it clean). Scan the whole `partial_movie_files/
  <Scene>/` for any that fail `ffprobe` to catch others. Nuking the folder also works
  (regenerable build artifact) but forces a full re-render. (Bit us 2026-08-13: agent
  fast-iterate kills left one truncated partial that blocked `render 18a` and the full scene.)
- **`render` runs manim with `--disable_caching` (from 2026-11-04), so manim no longer
  reuses a play's clip across renders.** Its cache keyed a clip on the objects' STATE, not
  the animation's CODE: an edit to a custom `interpolate_mobject` kept rendering the old
  clip, and `--recompute` (which bypasses OUR caches only) could not reach it. The snapshot
  cache and the per-subscene skip keys do the skipping, and they key on the code. Clips
  rendered before the change can still be stale; deleting a scene's
  `partial_movie_files/` clears them. The corrupt-partial failure above now needs a
  partial left over from before the change, or an interrupted render's own.

## Snapshot cache (`bpkfigures/scene.py`)
- Rendering one subscene loads the LATEST VALID snapshot at or before the prior
  subscene, then replays only the gap (frames skipped). So after editing subscene
  h, `render NNi` loads g's still-valid snapshot and replays just h — it does NOT
  rebuild the whole prefix. Combined with lazy building (above), editing a
  subscene's `_setup_<name>` invalidates only that subscene onward, so the heavy
  early build-up stays cached.
- **Snapshot key = `SNAPSHOT_VERSION` + what the subscenes REACH** (`_reach_parts`,
  from 2026-11-05, version 7). It starts from `setup_scene` + subscenes a..itself and
  follows what they use, across modules: the source of every project function and
  class reached, and the VALUE of every constant read (default arguments and class
  attributes included). Names are told apart by BYTECODE: a global read resolves
  through the function's module, an attribute only to the scene's own methods
  (`self.x`), so `board.tiles` never pulls in a function called `tiles`. Two
  conservative catch-alls: a module used as an object (`mod.x`), imported inside a
  function, or holding a constant with no stable repr is hashed WHOLE; and every
  reached module's top-level code that is not a definition, an import or a plain name
  assignment (a registration call, an `if` block) always counts. Framework methods run
  without being named (`construct`, `setup`, ...) are seeded from the scene's project
  base classes. So editing `assets/tiles.py` re-keys only the beats that use loose
  tiles, and a scene's first beats survive edits to code they never touch. (Before:
  every project file the scene imported, so any asset or shared-module edit threw away
  every snapshot of the scene; and before 2026-09-30, every `.py` in both trees.)
  - **Reprs must be stable across processes**: sets print in sorted order
    (`_canon`), since a set's repr order follows per-process string hashing. That was
    measured: a stray `_NEVER_PICKLE` set made every render miss.
  - The per-clip skip key (`render._video_key`) and the thumbnail key use the same
    reach, WITH the sound settings. **Sound-effect FILES are keyed per clip too**
    (`_sfx_hash`, 2026-11-05): only the `.wav`s whose names appear quoted in what the
    clip's OWN subscene reaches (its calls on objects built earlier, `self.pie.fan_all`,
    resolved through every class reached so far). Before, every clip hashed the whole
    library, so adding one sound re-rendered every clip of every scene. Checked on 03
    and 02: every beat finds every sound it plays; adding `tonal-whoosh.wav` re-keys
    exactly the five 03 beats that play it. A sound name built at runtime (an
    f-string) would be missed: give each name literally (a constant is fine).
  - **Verified 2026-11-05** in memory on scene 03 (a `tiles.py` constant re-keys from
    03c, `board.py` from 03a, `pie_chart.py` from 03j, a sound only the clip key) and
    by real renders (02c, then 02d and 02e loading the snapshot before them).
  - A snapshot MISS prints WHICH term changed: `srchash` (whole-hashed modules and
    side effects) vs `digest` (reached code and values). Bump `SNAPSHOT_VERSION` to
    force-invalidate.
  - **Blind spots**: a CLASS attribute read via `self.X` on the scene (as before); code
    reached only dynamically (`getattr(obj, "name")`, a callback stored in a
    registry); and a non-`.py` file read at import into something whose repr is not
    stable (a module-level Mobject built from an image). A file a subscene OPENS is
    covered since 2026-11-09 (`render` drops the snapshots it made stale, see the skip
    bullets above), and a cache read at import is covered through the constants beats
    read.
- **NO MODULE-LEVEL VARIABLE THAT FILLS IN DURING A RENDER, in anything a scene imports.**
  The key hashes the VALUE of every module constant a beat reaches, so a cache kept as
  `_DATA = None` and filled on first use gives the key one value when the beat SAVES its
  snapshot and another when the next render LOADS it: every snapshot of the scene misses,
  every time. Cache with `functools.lru_cache` on the loading function instead. `scene.py`
  now catches this (`_check_key_drift`): a save whose key differs from the one computed
  when the render started prints `[bpk] WARNING: snapshot key changed DURING this render`
  with the names that changed. Treat that line as a bug to fix, not noise. (Bit us
  2026-12-21, minesweeper 01: `infinite_board.py`'s `_DATA` and `_TILES` made every load
  of the scene miss.)
- **SOUND SETTINGS LIVE IN A FILE NAMED `sounds.py`, WHICH THE SNAPSHOT KEY LEAVES OUT**
  (2026-11-05, `scene.AUDIO_ONLY_FILE`). A sound cannot change a frame, yet with the
  gains and peaks in `config.py` every retuned sound threw away every snapshot of every
  scene (wheel-of-fortune 03a/03b, minutes each, rebuilt after a bubble timing moved).
  The names it defines and its top-level code are dropped from the snapshot's reach; the per-clip skip key (`render._video_key`) still covers both, so a changed
  sound re-renders the clips that play it. The video's `config.py` does `from sounds
  import *`. **Only sound settings go there**: anything that affects a frame put in
  `sounds.py` would leave stale snapshots behind. wheel-of-fortune is the reference.
- **A scene-file MODULE CONSTANT the subscene reads IS captured in its digest —
  editing it invalidates the snapshot.** The digest repr's the VALUE of every
  module-level constant a subscene's code closure references, of ANY stable-repr
  type — scalars, `np.ndarray` position vectors (`LEFT_SC`, a `COL4_W`), enums,
  dataclasses — so tuning a top-of-file layout constant re-renders correctly. Two
  residual edge cases where the digest can still miss a real change, so
  reach for `--recompute` if a constant edit seems to do nothing: a constant whose
  `repr` carries a memory address (`<Foo at 0x…>`, e.g. a module-level Mobject —
  deliberately not captured, as the address would poison the cache) and a *huge*
  numpy array (numpy truncates its repr with `…`, so two differ only past the
  cutoff). Ordinary layout/position/size constants are safe.
- **A scene HOOK called from a shared asset IS followed (fixed 2026-10-07).** The digest
  walks a subscene's own code within the scene file; an INHERITED method (a shared
  asset's, e.g. StacksView._move_view) is now walked for NAMES ONLY, so a scene
  override it calls back into (08's `_callout_spec`, reading `CALLOUTS`) and the
  constants that override reads are captured. Before, moving SALET in 08's `CALLOUTS`
  left every snapshot AND every skip key "unchanged", so 08b was skipped and 08c on
  started from the old position. The asset's OWN source stays covered by the
  source hash, as before.
- **CLASS attributes are the blind spot — keep TUNABLE constants at MODULE level, and
  NEVER reference the scene class by name (`ClassName.attr`) inside a method.** The digest
  captures MODULE constants by value (above) but NOT a class attribute read via `self.X`
  (it's neither a walked method nor a module constant → invisible), so tuning a
  `class`-level constant silently does nothing until `--recompute`. Worse, naming the class
  (`Scene05._CACHE`) makes the digest fall back to hashing `inspect.getsource(THE WHOLE
  CLASS)` — so ANY edit to ANY method re-keys EVERY beat whose closure reaches that method
  (looks like random mass-invalidation; it's deterministic over-capture). So: put tunable
  sizes/counts/positions at MODULE level (captured → tuning invalidates); reserve class
  attributes for RUNTIME CACHES that should NOT be captured, and read them via `self._cache`
  (an attribute name), never `ClassName._cache`. (Bit us on hangman scene 05: a
  `Scene05._NUM_REF` number cache made every avg-number beat, g onward, re-render on any
  edit — the class-name reference dragged the whole class source into their digests.)
  **`render … --check` now WARNS on a `ClassName.attr` self-reference** (`lint.py`), so this
  footgun is caught at check time — fix the flagged line (`self.attr`) rather than ship it.
- Don't build a mobject carrying a LAMBDA updater (`always_redraw(lambda …)` or
  `.add_updater(lambda …)`) in `setup_scene` — the lambda can't be pickled, which
  breaks the whole scene's snapshot. Build those in the subscene. A BARE
  `ValueTracker` and static text pickle fine — keep them in setup and attach any
  updater in the body.

## Rendering during iteration (agent — keep the loop fast)
The slowest mistakes here are render round-trips, not thinking. Defaults:
- **A render the user is waiting on comes before any background catch-up run.** When
  the user asks for a change while an agent-started catch-up or sweep render is running
  or queued, stop the catch-up by its PID, render the requested change first, then
  restart the catch-up for whatever it had not reached. Never queue the user's change
  behind a sweep. (Bit us 2026-11-12: a split of wheel-of-fortune 04a was queued behind
  an every-scene sound catch-up; the user: "This should really take priority.")
- **A wait-for-render loop waits on a PID, never on `pgrep -f <pattern>`.** The loop's
  own command line contains the pattern, so it matches itself and waits forever. (Bit
  us 2026-11-12: three queued catch-up renders sat 30-45 minutes and never ran.)
- **Render ONLY the subscene(s) you changed**, never the whole scene unless geometry
  changed everywhere. `render NNk` replays the prefix once; `NN sub`/`NN all` rebuilds
  all subscenes (much slower).
- **BEFORE EDITING A SHARED FILE OR REGENERATING A CACHE, SAY WHAT IT WILL RE-RENDER.**
  Every clip and snapshot is keyed on the code and data it reaches, so an edit to a
  shared module (`assets/*.py`, `config.py`, `bpkfigures/`) or a regenerated
  `*_cache.json` re-renders every beat that reaches it, in every scene — and an edit to
  `bpkfigures/scene.py`'s framework methods re-renders EVERY clip of EVERY video. So:
  - **A change about DISPLAY ONLY (a label, a colour, a position) goes in the scene, in
    the beats that show it**, not in a data module, a cache or a shared asset, unless the
    user asks for it there.
  - **When the shared route is the only one, name the cost to the user first** ("this
    re-renders 07j-x" / "this re-renders every scene"), and batch shared edits so one
    render pays for all of them.
  - The tell: you are about to edit a file under `assets/` or `bpkfigures/`, or run a
    `*_data.py`, to change something one scene shows.
  - (Bit us 2026-11-09: to rename one bar's label, "Never" to "All", the agent edited
    07's data module and regenerated its cache. The whole-assets/ hash then re-rendered
    every scene of the video. Putting the word in the scene would have re-rendered four
    beats. The first fix for the hash then edited `scene.py`, which would have re-keyed
    every clip of every video, and was caught only by a test render.)
- **Verify with ≤2 frames, for OBJECTIVE issues only** (wrong number/position/
  overlap/clipping). The user judges feel/timing from the video far better than the
  agent from stills — don't frame-hunt.
- **A frame is only evidence if the render ACTUALLY RAN FRESH this time — confirm that
  before you conclude anything from it.** The trap: a `cd`-reset (git resets cwd to the
  repo root) makes the next `render NN` fail silently with "No file matching NN*.py", so
  you read a STALE frame from an earlier build and "diagnose" a bug that's already fixed
  (or never existed). So: check the render's own output says it rendered (not "No file
  matching"), `cd scenes/` in its OWN call before every render batch, and prefer
  introspection (dump the mobject's opacity/position/identity to a file and READ it) over
  re-rendering-and-squinting for an OBJECTIVE fact. And if the USER says they don't see
  the problem you think you see, BELIEVE THAT — re-verify from a clean render before
  spending another cycle; their video is ground truth, your maybe-stale frame is not.
  (Bit us on hangman 05: chased a "number won't fade" bug through many round-trips off
  stale frames from cwd-reset render failures — the user didn't even see it.)
- **Inspect a render ADVERSARIALLY — not "the end looks right".** For any change, check
  (a) the SPECIFIC element that changed + its neighbours, (b) the CORNERS/CENTRE for
  leftovers/duplicates, and (c) for a MOTION change, at least one MID-frame. The END
  frame HIDES objective motion bugs — a lingering copy, a switched-out source, a blob
  morph — even when it can't judge feel. "End grid looks right → done" shipped a doubled
  tree, a source switch-out, and lingering tallies on hangman `05optimal` before the user
  caught them. (This is OBJECTIVE artifact-hunting via mid-frames; motion FEEL is still
  the user's call, per the trip-wire below.)
- **When the user names a SPECIFIC beat/element as broken — or asks whether you CHECKED
  it — render THAT EXACT thing and LOOK at it FIRST, before any other work and before
  answering.** Do NOT verify a NEIGHBOUR (the beat before/after, the empty state before
  the change, the end state) and infer the flagged thing works; do NOT answer "did you
  check X?" by talking about something else. Render X, read the frame, THEN respond. A
  render of the specific broken beat is the ONLY acceptable evidence that it's fixed —
  a passing `--check`, a neighbour that looks right, or an OLD frame from before a
  restructure are all worthless here. (Bit us badly on hangman scene 16: the tier-fill
  beats e–i rendered NOTHING for several iterations; each "verification" looked only at
  the neighbouring beats — the empty grid before the fills, the win after — and inferred
  the fills worked from a stale pre-restructure frame, so the break survived multiple
  rounds, including one where the user asked point-blank whether it had been checked and
  got an answer about an unrelated bug instead of a render.)
- **Every spatial/quantitative claim carries its SOURCE inline — the printed number
  you pulled, or the words "eyeballed, not verified."** A bare spatial claim ("margins
  look even", "it's centred") IS the violation: the missing number is the tell you
  LOOKED instead of measured. Two ways a "measurement" is really a guess: (a) squinting
  at a 480p thumbnail — MEASURE means real coordinates (`get_left/right/top/bottom/
  center` via a one-off `print`), because margins/fit read deceptively at low res;
  (b) reading true coords but comparing them to a MADE-UP constant (frame bounds
  recalled as 7.11/4.0 vs the real 8.0/4.5) — a correct ruler at the wrong zero
  confirms nonsense, so any constant a claim rests on is READ from config, not
  recalled. NEVER pronounce how something LOOKS as fine — show the user; objective =
  a number you measured, not an impression.
- **A conclusion that contradicts what the render plainly shows means a wrong
  ASSUMPTION — STOP and find it, don't assert past it.** "The card is taller than the
  frame" while the frame shows the whole card with margins is impossible — the
  impossibility signals a false input (here, the frame size). When your numbers and the
  picture disagree, hunt the bad input before more edits, don't repeat the claim louder.
- **After changing a beat, render THAT beat and glance at its NEIGHBOURS.** Beats carry
  shared state (same dice, label, running number), so a change often reads wrong only in
  the beat before/after — a value equal to the previous beat's, a die that dips then
  straight back up across a hand-off, text that now overflows. A `--check` is NOT a
  render: render the beat, look, scan the seams.
- **ALWAYS run `render NN --check` before handing off a scene you touched.** Instant,
  and it LINTS (warn-only) for the slips prose can't catch mid-edit (raw `Text(...)`,
  inlined-hex/off-palette colour, one-use `run_time` local). FIX every `[lint]
  file:line` or flag why it stays — a lint line you neither fixed nor mentioned is a
  miss you shipped. It's additional to rendering the beat to LOOK, not a substitute; a
  nudge, never a gate.
- **TRIP-WIRE: a 2nd render of the same subscene to re-judge how it LOOKS = frame-
  hunting feel — STOP and hand off.** One objective-check render per change, then the
  user takes over. Stills judge only objective spatial facts (count/position/overlap/
  clipping), NOT motion or whether an animation "reads" — never diagnose a motion/feel
  problem from a still; that's the user's call from the video.
  - **If the problem IS motion — drift, pop, a fade that "reads wrong", camera coupling —
    it is UNVERIFIABLE from a still, FULL STOP.** Say so and hand the render to the user;
    do NOT declare a motion beat "fixed"/"working"/"verified" from a frame. Doing so spins
    a poison loop: patch a symptom → "confirm" it from a still → ship → the user watches the
    VIDEO and finds it still broken → repeat. (Bit us 2026-08-07 for ~a dozen rounds on one
    transition: each still "looked right" while the motion was wrong.) A still can confirm
    the END STATE is correct; it can say NOTHING about the path taken to get there.
- **TRIP-WIRE #2: the SAME thing broke twice? STOP patching symptoms — name the ROOT CAUSE
  and the fork out loud before attempt three.** Two flavours, both fatal to iterate past:
  (a) a repeated *comprehension* miss (wrong game state, quantity, turn) — the fix is a
  QUESTION about what the beat depicts, not another guess; (b) a repeated *mechanism* miss —
  the same machinery keeps producing new artifacts (fix the drift → now it pops → fix the
  pop → now an edge shows). (b) is an ARCHITECTURE problem, not an implementation bug: the
  symptoms are all downstream of ONE wrong structural choice, so patching them one at a time
  never converges. Stop, state "these are all symptoms of X", and either reframe X or surface
  the design fork to the user — do NOT ship attempt three of a band-aid. (Bit us 2026-08-07:
  letter-drift/dot-pop/board-edge were all one moving-camera coupling; ~10 band-aids before
  the one-line reframe — pin the camera — dissolved them all.)
  - **When the mystery is in the FRAMEWORK/TOOLING (a cache miss, a stale render, a hash that
    "randomly" changes), STOP theorizing and INSTRUMENT: add a targeted diagnostic that PRINTS
    the actual cause, then read it — don't chase hypotheses through render after render.** A
    silent failure path (an `except: return False`, a key compared but not reported) is itself
    the bug to fix first: make it SAY why. And when the diagnostic is broadly useful, LEAVE it
    in — a permanent one-glance answer beats re-deriving it next time. (Bit us this session: the
    "random 200-animation replay" got chased through RecursionError and "non-determinism" guesses
    across a dozen renders; the moment a `_load_snapshot` miss-log + a source-file-set dump were
    added, the real cause — `_source_hash` hashing every SIBLING scene, so editing scene 06
    invalidated scene 05 — fell out immediately. The miss-log stayed in.)
- **If a fix to a USER-SPECIFIED shape/layout hits a snag, revert to exactly what they
  asked and flag-ask — do NOT swap in a different design.** Substituting your own
  concept, even to solve a real problem, is a silent override — the worst error here. A
  minimal animation/timing tweak is in scope; changing the shape/structure the user
  named is not.
- **Default to "minimal verify":** render the changed subscene(s) + ≤2 frames, then hand
  off. For a pure feel/timing pass, prefer edit-only (let the user render) — their
  fastest loop.
- **Animation timing: use trackers/updaters** (value- or `dt`-driven), NOT computed-time
  guesses (`Succession(Wait(t_guess), …)`) — guessed timings are fragile; a value/dt-
  driven effect fires correctly regardless of surrounding pacing.
- **A complex/novel beat: LOCK THE STATIC END-FRAME before animating.** Build the final
  composition, render the STILL, iterate structure/layout/colour/text to the user's
  approval FIRST — only then wire the motion. Animating while the target still changes
  guarantees rework: every design tweak invalidates the motion. (Bit us on hangman
  `05optimal` e/f: ~5 rounds re-doing motion on a static design still changing under it.)
- **Design an animation as a per-mobject LEDGER, not a choice of primitive.** Before
  coding a transition, write down for EACH on-screen mobject: does it MOVE (to where),
  TRANSFORM into which target, get CREATED, or get DESTROYED (how). REUSE existing
  mobjects by default; only create genuinely-new things. Transitions are PIECE-BY-PIECE
  (each node → its node, each edge → its edge); a whole-object `Transform`/
  `ReplacementTransform`/`TransformFromCopy` of a COMPOSITE (a tree, a card) pairs
  submobjects by index and reads as a chaotic blob morph or a switch-out. Give the
  builders ROLE HANDLES (`.root_dot`, `.kid[pat]`, `.levels`) so the pairing is by role,
  not fragile indices. (Bit us on `05optimal` e/f for ~6 rounds of exactly this.)
- **Manim gotchas that each cost render round-trips:**
  - **`FadeIn(mob, shift=v)` leaves `mob` at its CURRENT position** — it STARTS at
    `current − v` and ENDS where `mob` already is. So do NOT ALSO pre-shift the mob (a
    `mob.shift(DOWN*d)` before `FadeIn(mob, shift=UP*d)` stacks: the row ends `d` BELOW its
    slot, not at it). To rise a NEW row into a target slot, build it AT the target and pass
    the whole travel as the shift (`FadeIn(row_at_target, shift=UP*travel)`), or build it
    below and animate `.shift(UP*travel)` — pick one, never both. (Bit us on hangman scene
    20's reflow: newcomers landed 0.5 low — a persistent gap — AND only nudged 0.5 instead
    of rising from the bottom, silently dropping the script's "come up from the bottom" clause.)
  - **`mob.animate(rate_func=…).set_value(…)` — the CALL form — silently fails to
    animate a `ValueTracker` inside a multi-animation `play()`** (reads as a jump at the
    end). Use plain `mob.animate.set_value(…)`; put the rate_func on the `play()`.
  - **Two separate `ValueTracker`s driving ONE visual desync** — value on one,
    position/scale on another, so the motion finishes while the value lags. Drive linked
    properties from ONE tracker (value = `lerp(v0, v1, t)`, pos/scale from the same `t`).
  - **`scene.remove(submobject)` restructures the submobject's PARENT group** (detaches
    with side effects, can leave the group behind). Only `remove()` TOP-LEVEL mobjects;
    to drop an in-group text, rebuild the group or hard-clear (`for m in
    list(self.mobjects): self.remove(m)`).
  - **WHATEVER ARRIVES DRAWS ABOVE WHAT IS LEAVING OR ALREADY THERE — set its
    `z_index`, never trust add order.** manim draws in the order mobjects were added,
    and `play()` ADDS any animated mobject not already in the scene — so
    `FadeOut(VGroup(*dots))` puts that fresh group on TOP of a window added just
    before it, and the leaving dots draw over the arriving window. The same happens
    with any `FadeIn`/`Transform`/`animate` of a newly built group. So set the
    layering explicitly, as a matter of course — the user has had to ask for it
    repeatedly (wordle 20d, 2026-10-08: the 80,000 Hours window rising over the
    fading hour dots); it should never need asking.
    - **PREFER LOWERING WHAT LEAVES (`set_z_index(-1)`) TO RAISING WHAT ARRIVES.**
      `set_z_index` stamps only the pieces that exist NOW. A composite that adds
      pieces later — a browser window whose swipe builds fresh address and tab-title
      text — gets those at the default 0, UNDER its own raised bar: raising the
      window made every later address and title vanish (same scene, same day). Raise
      the arriving thing only when nothing will be added to it afterwards.
  - **A decoration hung on a composite as an ATTRIBUTE (not a submobject) is SKIPPED by a
    group `FadeOut`/`FadeIn` → it lingers.** `chart.xtitle = mob` (then `FadeIn(chart.xtitle)`
    separately) leaves `mob` OUTSIDE `chart`'s submobject tree, so a later `FadeOut(chart)`
    doesn't touch it and it stays on screen into the next beat. Add it as a real submobject
    (`chart.add(mob)`; keep the `.xtitle` handle for reference) so every group op includes it,
    or fade it explicitly. (Bit us on hangman scene 21: an added x-axis title lingered past the
    chart's fade-out.)
  - **A whole-object `Transform`/`ReplacementTransform`/`TransformFromCopy` of a COMPOSITE
    (tree, grid cell) pairs its submobjects BY INDEX** → a blob morph (parts fly to the
    wrong counterparts). Pair pieces EXPLICITLY by role and transform each to its match.
  - **Regrouping existing submobjects into a NEW `VGroup`, animating that, then
    `remove(original_container)` leaves the pieces ON SCREEN.** The original container is
    no longer in `scene.mobjects` (only its pieces are, added top-level), so `remove`/
    `FadeOut(container)` is a no-op → a lingering duplicate. Track and fade the ACTUAL
    on-screen mobjects, not the stale container.
  - **After a copy-based reveal (`TransformFromCopy` into nested pieces) the on-screen
    mobjects are dual-tracked** (top-level + nested), so later `FadeOut`/`remove` misbehave.
    `self.clear()` + `self.add(*clean_groups)` at the end re-establishes clean containers
    (seamless — the pieces are already at their final pose).

## Git / new repos
- **Commit and push WITHOUT asking — this OVERRIDES Claude Code's default.** In this
  project the agent has standing permission to checkpoint WIP, commit before a major
  rewrite, and push when a chunk is done. **Work on `main` — do NOT create side
  branches** (see § Concurrent sessions — one shared branch; a worktree in a separate
  window is the only sanctioned isolation). Keep the commit-message footer convention.
- **Commit at each working checkpoint — do NOT batch a multi-step change into one big
  commit.** The user prefers frequent, granular commits (one per working step that leaves
  the code good), staging each step's files by explicit path.
- **Write commit messages as literal `-m` flags (repeat `-m` per paragraph) — NEVER
  `git commit -m "$(cat <<EOF … EOF)"`.** The `$(…)`/heredoc is a command substitution,
  which NEVER auto-approves (forces a prompt) regardless of how the git allow-rules are
  set — the biggest single source of commit prompts a whole session (2026-07-27). Use
  `-m "subject" -m "body para" -m "footer"` instead.
- **Keep `<` and `>` OUT of commit-message text (and any allowlisted command's args) —
  they read as REDIRECTIONS and force a prompt even inside a quoted `-m` string.** The
  permission checker scans the raw command for `<`/`>` (per the redirection rule above)
  BEFORE it honours quoting, so an arrow like `A->B`, `X <-> Y`, or `foo->bar` in a
  commit message trips it every time (bit us 2026-08-11 — an `A <-> B` message prompted).
  Write "A to B", "X vs Y", "foo yields bar" — plain words, no angle brackets. Same for
  `|`, `&`, `;`, `(`, `)` if they'd land unquoted-looking in a message; safest to avoid
  shell metacharacters in `-m` text entirely.
- **For the CURRENT workspace repo, use BARE `git` (no `-C`).** Bare `git add <path>` /
  `git commit -m …` match the standing `Bash(git add *)` / `Bash(git commit *)` rules and
  do NOT prompt (verified 2026-07-28: a bare `git commit` ran clean where the SAME
  `git -C "<workspace abs-path>" commit` had prompted). **Do NOT use `git -C <abs-path>`
  for the workspace** — it prompts; an earlier "`git -C <working dir>` auto-approves"
  reading was a session-approval artifact, not the rule actually matching. cwd stays
  inside the workspace and git resets it to the repo root after any git call, so bare
  `git add <path-relative-to-cwd>` then a bare `git commit` just works. `git -C` is needed
  for OTHER repos (`bpkfigures`/`dotclaude`/umbrella) where cwd can't reach them; the
  allowlist now carries a catch-all **`Bash(git -C *)`** (a single trailing wildcard that
  matches any `git -C …`, spaces and all — the per-subcommand `git -C * <sub>:*` rules
  fail on space-paths) so those are prompt-free too. It's broad (any subcommand, any dir),
  so don't run destructive git via `-C` casually.
- Each video is its own git repo. The FIRST thing on a new video repo is a `.gitignore`
  (else renders get committed), covering at minimum: `media/`, `**/media/`, `*.mp4 *.mov
  *.wav *.mp3`, `__pycache__/`, `*.py[cod]`, `.venv/ venv/`, `.DS_Store`, AND the manim
  snapshot cache `animations/**/cache/` (50+ MB pickles/subscene — pure build artifact).
  These are project-specific (per-repo, not global); `battleship/.gitignore` is the
  template.
- NEVER commit `media/` renders OR `animations/**/cache/` pickles (if tracked, `git rm -r
  --cached <dir>` keeps them on disk). CAUTION: scope cache/pkl ignores to the animations
  tree — do NOT blanket-ignore `*.pkl`, since solver data under `math/data/` and
  `math/notebooks/data/` is intentionally tracked.
- **Notebooks vs `Script.md` in a commit sweep (e.g. `/push-videos`): commit notebooks,
  leave `Script.md`.** `math/notebooks/*.ipynb` are the synced math/exploration pipeline
  (`math/` is tracked + synced), so a forgot-to-commit sweep SHOULD commit them. But
  `animations/Script.md` is the Markdown EXPORT of a Google-Doc table (the Doc is canonical
  — that's why each cell flattens to one line on export), so a local edit is a regenerated
  export, not authoritative: do NOT auto-commit `Script.md` in a sweep — leave it dirty for
  the user to commit re-exports deliberately (same for a stray `scenes/Script.md` copy).

## Starting a new scene
How the user likes a brand-new `scenes/NN<name>.py` built:
- **Before the AGENT spins up a TEST/scratch scene, check the number isn't taken** —
  `ls animations/scenes/` for ANY file with that 2-digit prefix. Two files sharing a
  prefix (`95treewalk.py` + `95letterheat_test.py`) COLLIDE: `resolve` slices
  `target[:2]`, so `render 95` is ambiguous and addressing breaks. And usually a new
  test scene isn't even warranted — the work belongs in an EXISTING scene (more
  letter-view beats → the existing letter-view test scene, not a fresh file). So for
  agent-initiated test scenes: reuse the relevant scene, or pick a FREE prefix; don't
  blindly `Write` a new `NN<name>.py`. (This bit us: an unprompted new `95` test file
  collided with `95treewalk.py`.)
- **For CONTENT scenes the number is the USER'S call, NOT a free-slot search.** They
  usually already have the number in mind, and may deliberately INSERT a scene mid-
  sequence and bump the rest down (a renumber). Don't auto-avoid a "taken" number there
  or pick your own — follow the user's intended numbering, and do the renumbering they
  ask for.
- **FETCH THE SCRIPT YOURSELF — never ask the user to.** Run `fetch-script.sh` (the
  `/fetch-script` skill; it is allowlisted) from the video repo before starting or editing
  a scene, and again whenever the user mentions changing the script. The SessionStart hook
  refreshes `Script.md` only ONCE, at session start, so an edit the user makes in the Doc
  mid-session is not in the local file until someone fetches. Relay its `[WARN]`/`[FAIL]`
  lines. (Bit us 2026-11-06: the user changed 06's slope to -1/-1.5 in the Doc, and the
  agent asked THEM to run `/fetch-script` rather than running it.)
- **Orient before writing.** Read the OTHER scenes in this video first to match their
  structure/conventions (if it's the video's FIRST scene, read a previous video's).
  Reuse what exists — this video's `animations/assets/` and the shared `bpkfigures/`.
- **A SCENE IS BUILT IN PLAN MODE, AND THE PLAN IS THE PREFLIGHT: NO SCENE CODE UNTIL THE
  USER APPROVES IT** (the user's call, 2026-11-09). Building a NEW scene runs as
  `/build-scene` (`dotclaude/commands/build-scene.md`): `EnterPlanMode` first, read-only
  research, the full preflight below presented with `ExitPlanMode`, and the turn ENDS
  there. **Answers to the plan's questions are not approval of the plan**: fold them in and
  present it again. A deviation found while building is a stop-and-ask, never a docstring
  flag.
  - **EDITS TO AN EXISTING SCENE DO NOT GO THROUGH PLAN MODE** (the user, 2026-11-10: "you
    don't have to write up a plan for edits"), including new beats, new elements or a
    changed sequence the user asks for: go straight to the work. Choices the request leaves
    open are still asked as normal (AskUserQuestion) before building, and a deviation found
    while building is still a stop-and-ask. (Bit us the same day: asked for a new beat in
    wheel-of-fortune 12, the agent asked its questions, then entered plan mode and wrote
    up a plan for an edit.)
  (Bit us 2026-11-09: wheel-of-fortune 08 and 09 were built with no preflight shown. On
  09 the agent posted a partial table and four data questions, took the answers as a
  go-ahead, built all nine beats, and recorded its unlicensed choices in the docstring
  afterwards: a three-play beat the script said was simultaneous, a solve the script did
  not ask for, invented text.)
- **PREFLIGHT before writing OR editing a scene — write the map down first** (this
  turns the sparse-text and reuse rules into a gate; skipping it is HOW they get
  violated). In the chat, produce:
  (1) **each beat → the reference scene/section it matches** and the exact conventions
  to copy (grid shape, `flow_order`/ordering, sizes, buffs, helpers). A beat
  paralleling another scene ("the 252 from scene 1") MUST reuse that scene's actual
  layout, not a re-derivation.
  (2) **every on-screen text element → the literal column-2 phrase that licenses it.**
  Anything not in column 2 (titles, counts, helper labels) is DROPPED or flagged for
  approval — never silently added.
  (3) **the WHOLE of column 2 as a clause-by-clause checklist** — quote EVERY clause
  verbatim (animation directions included: "move dice down a row", "remove 4kind",
  "3 other configurations"), and next to each write what you'll build. A clause you'd
  deviate from, can't build, or would paraphrase gets FLAGGED-and-ASKED. The exact
  words ARE the spec (numbers, counts, "row", which box) — paraphrasing is HOW
  "wrong box"/"dropped instruction" errors happen. **Re-run this table against the
  built scene at handoff** and report every clause that still doesn't match.
  (4) **each beat → the column-1 VOICEOVER it pairs with — READ COLUMN 1, not column 2
  alone.** Column 2 is often terse ("skip most of the stuff", "montage"); the voiceover
  pins down what a beat actually depicts, so quote the paired column-1 text next to each
  beat before coding. When column 2 is vague about which game state/turn/quantity, the
  voiceover disambiguates (e.g. "the second reroll of turn 12" is the specific
  two-open-box turn-12 state with rest-of-GAME EVs, not a generic single-box
  illustration). If neither column pins it down, FLAG-and-ASK.
  (5) **each on-screen element → the shared helper/value it renders through — a STYLING
  pass, not just content. Write this out as a REUSE MAP, and put it in the scene's
  DOCSTRING (not just the chat) so it's permanent, greppable, and reviewable later.**
  One line per major element → the EXACT existing source it comes from: text →
  `crisp_text` (right `font_size`/`color`), never a raw `Text`; colours → the specific
  `style.py`/`config.py` name (score green/red, gold highlight, `ACCENT_FILL`), never a
  hand-picked hex; a prop / its ENTRANCE / box fill / flash / on-screen LAYOUT → the
  existing asset or a SIBLING scene's actual constants (`Scorecard.slide_in`, `flash_rows`,
  dice helpers, `game_board`'s `BLANK_*`/`HANG_*`), never a hand-rolled FadeIn or a
  re-derived layout. **This is the gate that catches REINVENTION: the failure mode isn't
  copying a constant and tweaking it — it's building a plausible NEW variant of something
  that already exists (a whole board layout, a chart style). Naming the source for every
  element forces you to look; an element you CANNOT name an existing source for is a HARD
  STOP — grep the assets AND the sibling scenes, and if there's genuinely no source,
  FLAG-and-ASK before building it. Never invent a variant of a thing a sibling scene
  already renders.** **Every element that appears or disappears gets its OWN entrance
  and exit line in the map, citing the `file:line` of the sibling `self.play` it copies**
  (`title in: FadeIn with the bars, 08histogram.py:369`). An element whose look is
  sourced but whose entrance is not is an unsourced element; an entrance with no
  citation is the same HARD STOP. (Because the map is user-visible at preflight, an invented entry gets
  caught BEFORE any code is built on it — the cheapest possible point.) **Re-run at
  handoff** on a verification frame: read the STYLING (text in `FONT`? colours semantic?
  reused props render as elsewhere?), not just position/overlap. **NOT new-scene-only —
  it re-runs whenever you ADD an element while EDITING; the tripwire is typing a new
  value/constant (see § Reuse over reinvention).**
- **The RIGHT column (animation) DRIVES the beats; two delimiters, `--` vs `---`, control
  whether the LEFT column (voiceover) advances.** `Script.md` is a 2-column Google-Doc table
  whose Markdown export FLATTENS each cell to ONE line (no newlines), so a scene's voiceover
  and animation would be two run-on blobs without delimiters. Read the RIGHT column top to
  bottom — each delimiter starts a NEW beat = subscene (a, b, c…):
  - **`---` (three hyphens)** → new beat AND advance to the NEXT left-column voiceover
    section. This is the "normal" boundary — its `---` lines up with a `---` in the left
    column.
  - **`--` (two hyphens)** → new beat that stays paired with the SAME left-column voiceover
    section as the beat before it. This is the sanctioned way for SEVERAL subscenes to share
    ONE voiceover section; it consumes no left-column delimiter.

  So: split the RIGHT column on both `--` and `---` → one beat per piece; split the LEFT
  column on `---` only; a beat advances the left pointer iff its leading delimiter was `---`.
  Example — right column `A -- B --- C` → beats a/b/c; a (A) and b (B) both pair with
  voiceover section 1, c (C) pairs with section 2 (the left column has 2 sections split by
  one `---`). If segments are letter-tagged (`a)` … `b)` …), pair by tag. This is what makes
  items (3)/(4) possible.
  - **BACKWARDS COMPATIBLE:** older scripts use ONLY `---` (no `--` anywhere), so every beat
    advances the left section — identical to the previous strict 1:1 zip. Nothing changes for
    an all-`---` script.
- **If a multi-beat scene's row has NO delimiters, STOP and ASK the user to add
  them — do NOT guess the boundaries** (the mapping is unrecoverable from the flattened
  export). A genuinely single-beat scene needs none; the trigger is several beats
  crammed into one run-on cell. Watch too for a MISMATCHED `---` count between columns:
  the left-column `---` count must equal the RIGHT-column `---` count (the `--` boundaries
  are ignored for this alignment — they add beats WITHIN a left section). An empty beat
  still needs an empty segment (`… --- (no change) --- …`); a `---` mismatch silently shifts
  the pairing, so flag it.
- **"Start with X" in column 2 means X is ALREADY ON SCREEN at the scene's first frame**
  (built and added in `setup_scene`), with no entrance animation. It is not "X comes in
  first". (Bit us on wheel-of-fortune 04, 2026-11-05: "Start with title Common Letter
  Patterns" was built as a title rising from the bottom.)
- **A beat with an EMPTY animation column (voiceover-only) gets NO subscene** — don't
  create a do-nothing `self.wait` subscene; its voiceover plays over the neighbours'
  framework holds. Still COUNT it when zipping (so later beats stay aligned), but skip
  emitting it. Removing a subscene shifts every LATER letter, orphaning the old
  highest-letter video (`resolve --clean` only cleans letters you render) — delete that
  orphaned `NN<letter>_*.mp4` by hand.
- **A WHOLE SCENE with voiceover and no animation column is NOT a voiceover-only scene: its
  animation is not written yet** (the user, 2026-11-10: "I never have voiceover only
  scenes"; it is almost always the scene after the one being built, and `Script.md` labels
  it "no subscene (voiceover only)"). Treat it as an ANIMATED scene when deciding how the
  scene before it ends (§ Scene structure: end with content up, the next scene rebuilding
  that frame). Never plan for its voiceover to play over the previous scene's last frame.
- **BUILD EVERY SUBSCENE THE SCRIPT GIVES — never stop partway through a scene.** If a
  scene's column 2 is written out, the user wants all of it built; when they want only
  part of a scene, they leave the rest unwritten. So "animate scene N" (or "the first
  half of N", when the script has more) means every beat it has. A beat blocked on a
  decision still gets built, with a FLAGGED stand-in where the decision lands, and the
  question asked at handoff. (Bit us 2026-11-06, wheel-of-fortune 07: asked for "the
  first half", the agent built a-d and stopped, though e-i were fully scripted.)
- **SUBSCENE COUNT MUST EQUAL BEAT COUNT — one `@subscene` per RIGHT-column beat (each
  `--`/`---`/`—`-delimited segment), NEVER more.** The subscene letters (a, b, c…) map 1:1
  onto the beats, in order. NOTE the beat count is the number of RIGHT-column segments, which
  can EXCEED the number of left-column voiceover sections — a `--` boundary adds a subscene
  under the SAME voiceover section (see the delimiter rule above), so several subscenes
  legitimately share one voiceover section. Do NOT invent extra subscenes beyond the
  delimiters, and do NOT split ONE beat across several. The
  trap is a MULTI-STEP beat — a whole played-out game, a montage, a several-guess
  sequence: it is written as ONE beat (one `—` segment), so it stays ONE subscene whose
  BODY unrolls the steps (a lockstep `for` over the guesses, or explicit per-step calls
  each with its own `run_time`). It does NOT become one subscene per guess. (A per-guess
  subscene is right ONLY when the SCRIPT gives each guess its own beat — e.g. the
  standalone 94chalkgame, where each guess IS a `—` segment; contrast the game INSIDE
  hangman scene 16's single beat j, which is one subscene.) Conversely a no-op beat (the
  thing it asks for is already true — "move the list to centre" when it's already centred)
  still gets its beat's subscene, but with an EMPTY/near-empty body (its VO plays over the
  static hold) — do NOT replace it with an invented animation. **At handoff, re-zip:
  list the beats a,b,c… and confirm exactly one subscene per beat, same letters.** (Bit
  us on hangman 05 and 16: a played-out game and an "establish" flourish were split/
  invented into extra subscenes, drifting the letter↔beat mapping the user tunes against.)
- **Start from a blank scene** (the setup_scene/@subscene pattern), not a copy — but
  informed by what you read above.
- **Build from the script.** Stick to what `Script.md` column 2 calls for — don't invent
  extra content, don't deliberately omit; fill genuine ambiguities only, and flag them.
  (See literal-implementation + verify-render under Process.)
- **Changing `assets/` or `bpkfigures/` is welcome — but ASK FIRST**; propose the shared
  change before making it, don't silently edit shared code.
- **Timing:** make sensible run_time guesses and name them on handoff (see Process);
  every animation/wait exposes a tunable `run_time` in the subscene body — see the
  run_time note in Scene structure.

## Process
- `Script.md` is reference, not a spec to enforce: do what the user asks and flag
  deviations.
- **Before EXTENDING or EXPLAINING an existing pipeline, write its OBJECTIVE out in one
  sentence — including every constraint — and get it confirmed.** "Minimises total guesses
  over 2315 answers, subject to solving every answer within 6" is a different sentence from
  "minimises expected guesses," and the difference is invisible until it bites. If you cannot
  write that sentence from the code, you do not understand the pipeline well enough to build
  on it or to describe it to the user. See § The numbers are the product for the bound/cap rule
  this backstops.
- **When an iteration changes WHAT'S DEPICTED — a game/card STATE, a value, which box is
  filled — RE-READ that beat's `Script.md` row FIRST.** Timing/layout/colour polish can be
  reasoned from the code, but a depicted-state change must be checked against the script —
  it's often the POINT of the beat. The failure mode: deep in polish you reason LOCALLY
  from the scene's constants ("opening this box reads better") and silently break the
  beat's meaning. The build PREFLIGHT reads column 1+2 per beat; this keeps that grounding
  alive through the ITERATION passes, where it lapses.
- **A CONTENT choice — WHICH words / examples / samples a beat SHOWS — is governed by the
  beat's VOICEOVER (`Script.md` column 1), not just column 2's mechanic; CITE the clause it
  serves at the point of decision.** Picking which items to display (the cutoff-region
  words, an example set, a sampled subset, a montage's words) must SERVE the voiceover's
  point, not merely satisfy column 2's slot. Before/while choosing, re-read that beat's
  column-1 voiceover, let its INTENT constrain the pick, and then RECORD that intent as a
  comment BESIDE the content flag (in the data module / asset) so the pick — and the next
  edit — can't drift from it. This extends the build-preflight "read column 1, not column 2
  alone" to DATA authoring and ITERATION, where the mechanic can look right while the
  SELECTION quietly misses the point. There's no static check for "does this content serve
  the voiceover" (it's semantic), so the enforcement IS this discipline: the flag cites its
  clause. (Bit us: scene-03's cutoff words were all recognizable, silently breaking the
  voiceover's "a cutoff where I knew about HALF the words near it" — the whole point of the
  beat. The fix was a familiar/obscure mix + the intent recorded on the flag.)
- **For animation FEEL/timing: build a quick ROUGH version, render + grab frames, iterate
  from the user's reaction.** Don't over-build the first pass; render and verify after
  every visual change.
- **Rough means low-polish, not partial scope.** On a first pass, rough in the WHOLE scene
  end-to-end (every beat wired up with guessed timings) — don't stop after a few beats; the
  user reacts to the complete arc.
- **Verify-render division of labor** (the user renders right after the agent): the agent
  renders 1–3 fast frames for OBJECTIVE issues (wrong position/overlap, clipping/z-order,
  an object that didn't appear, off-screen label, wrong number, frame overflow, size
  mismatch) — these cost a full round-trip if missed. The agent does NOT iterate on
  subjective FEEL (exact run_times, easing, holds) — the user judges that from the video.
- **Do NOT offer, propose, or ask about a "timing pass" — the user ALWAYS does timing
  themselves, AFTER recording the voiceover.** Leave every `run_time`/`wait` as an inlined,
  editable guess (per the run_time rules) and move on; do NOT end a handoff with "want me
  to do a timing pass?" or similar. Timing is entirely the user's, done later against the
  VO — the agent's job is the objective build, not the pacing. **Most of that pacing is no
  longer even in the code**: dwell is set by stretching the stills in DaVinci, so a beat
  that "needs to breathe" is an EDIT change, not a longer `wait` — see the SPEED-vs-DWELL
  rule under § Scene structure. (No need to enumerate the timing knobs at handoff either;
  they're all inline literals the user will sweep anyway.)
- **Every animation/wait exposes its `run_time`** in the subscene body so the user can
  retime — full rule in the run_time note under Scene structure.
- **Use extended thinking for scene-building** (geometry + sequencing): the costly mistakes
  are spatial (overlaps, a label centered on the panel edge not the cell, dice into a guide
  line) and timing ones — working coordinates out before coding prevents a render
  round-trip that dwarfs the thinking cost. Skip it for quick edits/lookups/config.
- **Build scenes ONE AT A TIME, by yourself — do NOT fan scene-building out to
  sub-agents.** A bulk pass (all scenes at once, and via agents) lost fidelity to
  column 2 and injected unwanted on-screen text — the user stashed the whole commit.
  One scene, implemented directly and iterated with the user, is the reliable path.
  (Read-only research/audit agents are fine; this is about scene CONSTRUCTION.)
- **For an algorithm/perf/math EXPERIMENT the user proposed, hand over a clean runnable
  PROTOTYPE early — don't run long measurement loops first.** The user is hands-on and
  drives the experimentation themselves. Put the prototype somewhere durable (a committed
  `math/` script, not scratchpad), expose the knobs clearly, do ONE quick correctness
  smoke-test, then hand off with a short usage note. Offer to help interpret or extend, but
  don't run long comparison sweeps on their behalf unless asked.
