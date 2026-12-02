"""Import a tree's FOOTAGE (non-manim clips) into its own DaVinci project.

    python -m bpkfigures.footage <tree-dir> [--segment NAME] [--timeline] [--switch] [--dry-run]

`<tree-dir>` is an animations tree: a video's `animations/` or its `bonus/`. Its
footage folder is `<repo>/footage/` for `animations/` (the long-standing place for
talking heads) and `<tree>/footage/` for any other tree, so the bonus video's clips
live in `bonus/footage/` beside its graphics. Files are taken in NAME order, which is
why recordings are named `A_intro.mov`, `B_wordle.mov`, ...: the letter IS the order.

  * Every clip not already in the Media Pool is imported into a `Footage` bin.
    A clip already there (matched by its file path) is left alone, so re-running
    after adding a clip imports just the new one.
  * `--timeline` also APPENDS, in name order, every clip not yet on the open timeline
    to its end (creating a timeline if the project has none). Placed clips are never
    moved or re-trimmed. A new clip whose letter sorts BEFORE one already placed is
    still appended at the end, and reported, since the API cannot insert mid-timeline.
  * The project is the tree's own (davinci.project_for_tree: `Wordle Bonus` for
    wordle's `bonus/`). With any other project open nothing is touched, unless
    `--switch`: then the open project is SAVED, the right one opened, the work done,
    it is saved, and the original reopened (davinci.in_project; whether undo history
    survives the round trip is untested).
  * `--dry-run` lists what it would import and append, and opens no connection.

SEGMENTS (`--segment ad`): a self-contained piece of the edit, such as a sponsor read,
kept in `footage/<segment>/` and kept OFF the main timeline:

    footage/ad/A_intro.mov  B_....mov     the recorded clips, in play order
    footage/ad/stock/  footage/ad/logos/  supporting media, any type, any folders

  * Everything is imported into a `<Segment>` bin (`Ad`), each subfolder into a sub-bin
    of the same name (`Ad/stock`, `Ad/logos`). Images and audio count, not only video.
  * `--timeline` appends the TOP-LEVEL clips, in name order, to a timeline of the
    segment's own name (`Ad`), created if missing, never to the main edit. On later
    runs only clips NEW to the Media Pool are appended: one taken off the timeline in
    the edit stays off. The open timeline is put back afterwards. Drop that timeline into the main one where the
    segment plays (the API cannot insert mid-timeline), or copy its clips across.
  * A segment run never touches the top level of `footage/` (the talking heads), and a
    plain run never looks inside a subfolder, so the two never mix.

One connection, one pass: everything is read, done and reported in a single run
(see CLAUDE.md § Scripting the user's open DaVinci project).
"""
import argparse
import os
import sys

from bpkfigures import davinci

VIDEO_EXTS = (".mov", ".mp4", ".m4v", ".mxf")
# A segment's supporting media may be stock stills, logos or audio as well as video.
MEDIA_EXTS = VIDEO_EXTS + (".png", ".jpg", ".jpeg", ".tif", ".tiff", ".psd",
                           ".wav", ".mp3", ".aif", ".aiff", ".m4a")
BIN = "Footage"


def repo_root(path):
    d = os.path.abspath(path)
    while d != os.path.dirname(d):
        if os.path.isdir(os.path.join(d, ".git")):
            return d
        d = os.path.dirname(d)
    raise SystemExit(f"no git repo above {path}")


def footage_dir(tree):
    tree = os.path.abspath(tree)
    if os.path.basename(tree) == "animations":
        return os.path.join(repo_root(tree), "footage")
    return os.path.join(tree, "footage")


def clips(fdir):
    if not os.path.isdir(fdir):
        raise SystemExit(f"no footage folder: {fdir}")
    out = [os.path.join(fdir, f) for f in sorted(os.listdir(fdir))
           if not f.startswith(".") and os.path.splitext(f)[1].lower() in VIDEO_EXTS]
    if not out:
        raise SystemExit(f"no clips in {fdir}")
    return out


def segment_media(sdir):
    """{subfolder relative to the segment ('' = top level): [files in name order]}."""
    if not os.path.isdir(sdir):
        raise SystemExit(f"no segment folder: {sdir}")
    out = {}
    for d, subs, files in os.walk(sdir):
        subs[:] = sorted(x for x in subs if not x.startswith("."))
        got = [os.path.join(d, f) for f in sorted(files)
               if not f.startswith(".") and os.path.splitext(f)[1].lower() in MEDIA_EXTS]
        if got:
            rel = os.path.relpath(d, sdir)
            out["" if rel == "." else rel.replace(os.sep, "/")] = got
    if not out:
        raise SystemExit(f"no media in {sdir}")
    return out


def _sub_bin(mp, parent, name):
    for sub in parent.GetSubFolderList() or []:
        if sub.GetName() == name:
            return sub
    return mp.AddSubFolder(parent, name) or parent


def _work(r, files, timeline, segment=None, groups=None):
    proj = r.GetProjectManager().GetCurrentProject()
    mp = proj.GetMediaPool()

    pooled = {}
    for folder in davinci._walk_folders(mp.GetRootFolder()):
        for c in folder.GetClipList() or []:
            p = davinci._clip_path(c)
            if p:
                pooled[os.path.abspath(p)] = c

    # (sub-bin path, files): the one Footage bin, or a segment's bin and its sub-bins.
    plan = list(groups.items()) if segment else [("", files)]
    top = davinci._get_or_make_bin(mp, segment.title() if segment else BIN)
    new = [f for f in files if f not in pooled]
    if new:
        prev = mp.GetCurrentFolder()
        for rel, fs in plan:
            todo = [f for f in fs if f not in pooled]
            if not todo:
                continue
            b = top
            for part in [p for p in rel.split("/") if p]:
                b = _sub_bin(mp, b, part)
            mp.SetCurrentFolder(b)
            for item in mp.ImportMedia(todo) or []:
                pooled[os.path.abspath(davinci._clip_path(item))] = item
        if prev:
            mp.SetCurrentFolder(prev)
    for rel, fs in plan:
        for f in fs:
            tag = "imported" if f in new else "already in pool"
            if f not in pooled:
                tag = "IMPORT FAILED"
            name = os.path.basename(f) if not rel else f"{rel}/{os.path.basename(f)}"
            print(f"  {name:40s} {tag}")
    if not timeline:
        return 0 if all(f in pooled for f in files) else 1
    if segment:
        return _segment_timeline(proj, mp, segment.title(), groups.get("", []), pooled, set(new))

    tl = proj.GetCurrentTimeline()
    if tl is None:
        tl = mp.CreateEmptyTimeline("Timeline 1")
        if tl is None:
            print("[footage] could not create a timeline")
            return 1
        print(f"[footage] created timeline {tl.GetName()!r}")
    placed = davinci._timeline_sources(tl)
    todo = [f for f in files if f in pooled and f not in placed]
    if not todo:
        print(f"[footage] every clip is already on {tl.GetName()!r}")
        return 0
    last_placed = max((f for f in files if f in placed), default=None)
    for f in todo:
        if last_placed and f < last_placed:
            print(f"  NOTE {os.path.basename(f)} sorts before {os.path.basename(last_placed)}, "
                  f"which is already placed; it goes at the END, move it by hand")
    got = mp.AppendToTimeline([pooled[f] for f in todo]) or []
    print(f"[footage] appended {len(got)} of {len(todo)} clip(s) to {tl.GetName()!r}:")
    for ti in got:
        mpi = ti.GetMediaPoolItem()
        kind, idx = ti.GetTrackTypeAndIndex() if hasattr(ti, "GetTrackTypeAndIndex") else ("?", "?")
        print(f"  {mpi.GetName() if mpi else ti.GetName():32s} {kind} {idx}")
    return 0 if len(got) >= len(todo) else 1


def _layout(tl):
    """[(kind, index, name, audio subtype)] for every track of a timeline."""
    out = []
    for kind in ("video", "audio"):
        for n in range(1, tl.GetTrackCount(kind) + 1):
            out.append((kind, n, tl.GetTrackName(kind, n),
                        tl.GetTrackSubType(kind, n) if kind == "audio" else ""))
    return out


def _main_timeline(proj, name):
    """The timeline the segment goes back into: the open one, unless that IS the
    segment's, then the project's first other timeline."""
    cur = proj.GetCurrentTimeline()
    if cur is not None and cur.GetName() != name:
        return cur
    for i in range(1, proj.GetTimelineCount() + 1):
        t = proj.GetTimelineByIndex(i)
        if t and t.GetName() != name:
            return t
    return None


def _build_segment_timeline(proj, mp, name, main, items):
    """A new timeline `name` with MAIN's track layout (names, order, mono/stereo), so
    a clip on its track N goes back onto the main timeline's track N. NO extra tracks:
    a voiceover recorded for the segment goes on Voice like every other recording,
    once the camera audio it replaces is deleted (the user's call, 2026-12-01).
    The clips go on V1/A1 in order.

    Learned by test (2026-12-01, Resolve 21): a timeline's last audio track cannot be
    deleted, but a track can be inserted at any index, so the layout is inserted in
    front of the default track, which is then deleted. Clips placed with a trackIndex
    keep video and audio linked. AppendToTimeline's `endFrame` is EXCLUSIVE: the
    placed clip is endFrame - startFrame frames long."""
    tl = mp.CreateEmptyTimeline(name)
    if tl is None:
        return None
    proj.SetCurrentTimeline(tl)
    for n in range(2, main.GetTrackCount("video") + 1):
        tl.AddTrack("video")
    for n in range(1, main.GetTrackCount("video") + 1):
        tl.SetTrackName("video", n, main.GetTrackName("video", n))
    na = main.GetTrackCount("audio")
    for n in range(1, na + 1):
        tl.AddTrack("audio", {"audioType": main.GetTrackSubType("audio", n), "index": n})
    tl.DeleteTrack("audio", na + 1)
    for n in range(1, na + 1):
        tl.SetTrackName("audio", n, main.GetTrackName("audio", n))
    rec = tl.GetStartFrame()
    infos = []
    for mpi in items:
        frames = int(mpi.GetClipProperty("Frames") or 0)
        infos.append({"mediaPoolItem": mpi, "startFrame": 0, "endFrame": frames,
                      "trackIndex": 1, "recordFrame": rec})
        rec += frames
    mp.AppendToTimeline(infos)
    return tl


def _check_segment(tl, main):
    """Report every track where the segment timeline differs from the main one,
    including a track the main timeline does not have."""
    seg = {(k, n): (nm, st) for k, n, nm, st in _layout(tl)}
    ref = {(k, n): (nm, st) for k, n, nm, st in _layout(main)}
    bad = [f"{k} {n}: {seg.get((k, n))} here, {ref.get((k, n))} in {main.GetName()!r}"
           for (k, n) in sorted(set(seg) | set(ref)) if seg.get((k, n)) != ref.get((k, n))]
    for line in bad:
        print(f"  LAYOUT {line}")
    if not bad:
        print(f"[footage] {tl.GetName()!r} has {main.GetName()!r}'s track layout")


def _segment_timeline(proj, mp, name, files, pooled, new=()):
    """Append the segment's unplaced top-level clips, in name order, to the timeline
    called `name` (created if missing, with the main timeline's track layout); then
    put back the timeline that was open."""
    files = [f for f in files if f in pooled]
    if not files:
        print(f"[footage] no top-level clips to put on {name!r}")
        return 0
    prev = proj.GetCurrentTimeline()
    main = _main_timeline(proj, name)
    tl = None
    for i in range(1, proj.GetTimelineCount() + 1):
        t = proj.GetTimelineByIndex(i)
        if t and t.GetName() == name:
            tl = t
    try:
        if tl is None:
            if main is None:
                print("[footage] no main timeline to copy the track layout from")
                return 1
            tl = _build_segment_timeline(proj, mp, name, main, [pooled[f] for f in files])
            if tl is None:
                print(f"[footage] could not create timeline {name!r}")
                return 1
            print(f"[footage] created timeline {name!r} with {main.GetName()!r}'s tracks, "
                  f"from {len(files)} clip(s), in order:")
            for f in files:
                print(f"  {os.path.basename(f)}")
            _check_segment(tl, main)
            return 0
        if main is not None:
            _check_segment(tl, main)
        proj.SetCurrentTimeline(tl)
        # Only clips imported in THIS run are placed. A clip already in the pool but
        # not on the timeline was taken off it by hand during the edit, and a re-run
        # must never put it back (2026-12-02: one did, appending C_Unboxing again).
        placed = davinci._timeline_sources(tl)
        todo = [f for f in files if f in new and f not in placed]
        off = [f for f in files if f not in new and f not in placed]
        if off:
            print(f"  left off {name!r} (removed in the edit, not re-added): "
                  + ", ".join(os.path.basename(f) for f in off))
        if not todo:
            print(f"[footage] no new clips for {name!r}")
            return 0
        last_placed = max((f for f in files if f in placed), default=None)
        for f in todo:
            if last_placed and f < last_placed:
                print(f"  NOTE {os.path.basename(f)} sorts before {os.path.basename(last_placed)}, "
                      f"which is already placed; it goes at the END, move it by hand")
        got = mp.AppendToTimeline([pooled[f] for f in todo]) or []
        print(f"[footage] appended {len(got)} of {len(todo)} clip(s) to {name!r}")
        return 0 if len(got) >= len(todo) else 1
    finally:
        if prev is not None:
            proj.SetCurrentTimeline(prev)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("tree", help="the animations tree: <video>/animations or <video>/bonus")
    ap.add_argument("--timeline", action="store_true",
                    help="also append unplaced clips, in name order, to the open timeline")
    ap.add_argument("--switch", action="store_true",
                    help="open the tree's project if another is open, then reopen it")
    ap.add_argument("--segment", metavar="NAME",
                    help="work on footage/NAME/ (e.g. ad): its own bin and its own timeline")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)

    tree = os.path.abspath(a.tree)
    project = davinci.project_for_tree(tree, repo_root(tree))
    groups = None
    if a.segment:
        sdir = os.path.join(footage_dir(tree), a.segment)
        groups = {rel: [os.path.abspath(f) for f in fs]
                  for rel, fs in segment_media(sdir).items()}
        files = [f for fs in groups.values() for f in fs]
        print(f"[footage] segment {a.segment!r}: {len(files)} file(s) in {sdir} -> project "
              f"{project!r}, bin {a.segment.title()!r}, timeline {a.segment.title()!r}")
        if a.dry_run:
            for rel, fs in groups.items():
                print(f"  {rel or '(top level: the timeline clips)'}")
                for f in fs:
                    print(f"    {os.path.basename(f)}")
            return 0
    else:
        files = [os.path.abspath(f) for f in clips(footage_dir(tree))]
        print(f"[footage] {len(files)} clip(s) in {footage_dir(tree)} -> project {project!r}, bin {BIN!r}")
        if a.dry_run:
            for f in files:
                print(f"  {os.path.basename(f)}")
            return 0

    r = davinci.get_resolve()
    if r is None:
        print("[footage] DaVinci Resolve is not reachable; nothing imported")
        return 1
    open_name = davinci.open_project_name(r)
    if open_name == project:
        return _work(r, files, a.timeline, a.segment, groups)
    if not a.switch:
        print(f"[footage] {open_name!r} is open, not {project!r}; open it (or pass --switch)")
        return 1
    with davinci.in_project(project, r) as ok:
        if not ok:
            return 1
        return _work(r, files, a.timeline, a.segment, groups)


if __name__ == "__main__":
    sys.exit(main())
