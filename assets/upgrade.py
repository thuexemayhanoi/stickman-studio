"""V2 art direction and executable enhancements by catalog kind."""
from __future__ import annotations

from itertools import pairwise


def _softer_tracks(tracks, keys, action, number):
    # Preserve original keyed silhouettes while adding anticipation and recovery.
    # These are visual control curves, not a model for physical martial arts.
    first, second = tracks[:2]
    end_before, end = tracks[-2:]
    anticipate = .11 + (number % 4)*.025
    recover = .34 + (number % 3)*.09
    prep = {"t": round(first["t"] + (second["t"] - first["t"])*.34, 5)}
    settle = {"t": round(end_before["t"] + (end["t"] - end_before["t"])*.62, 5)}
    for key in keys:
        delta = second[key] - first[key]
        if key == "root_y" and action in {"hop", "bounce"}:
            prep[key] = round(first[key] + abs(delta)*anticipate, 5)
        else:
            prep[key] = round(first[key] - delta*anticipate, 5)
        settle[key] = round(end[key] + (end_before[key]-end[key])*recover, 5)
    return [first, prep, *tracks[1:-1], settle, end]


def upgrade_catalog(rows):
    """Attach V2 values, rebuilding combination tracks from V2 child clips."""
    indexed = {row["id"]:row for row in rows}
    for row in rows:
        kind, p = row["kind"], row["params"]
        n = int(row["id"].rsplit("-", 1)[1])
        k = (n-1)%5
        if kind == "character":
            p.update(rim_strength=round(.23+.065*k,3), head_ratio={"round":1., "oval":.79,
                      "rounded_square":.94}[p["head"]],
                     stroke=min(7,p["stroke"]+1), badge=p["marker"], line_finish="soft_outline")
        elif kind == "background":
            p.update(ornament_count=5+n%7, glow_mix=round(.15+.035*k,3), horizon=.54+(n%3)*.022,
                     parallax=round(.10+.034*k,3))
        elif kind == "camera":
            p.update(drift=round(.012+.0038*n,4), settle=round(.60+.021*n,3),
                     angle_deg=round((-1)**n*(.18+.08*n),2), pacing=("glide","dolly","focus")[n%3])
        elif kind in {"basic_motion","sport_motion"}:
            keys=[key for key in p["tracks"][0] if key!="t"]
            p["tracks"]=_softer_tracks(p["tracks"], keys, p["action"], n)
            p.update(loop="anticipate_recover", foot_policy="anchored_unless_airborne")
        elif kind == "vfx":
            p.update(core_alpha=round(min(.92,p["opacity"]+.08),3), taper=round(.8+.18*k,3),
                     line_weight=round(.91+.10*k,3), squash=round(.68+.065*k,3))
        elif kind == "sfx":
            p.update(attack=round(.004+.0023*k,4), body_mix=round(.055+.023*k,3),
                     overtone=round(.025+.013*k,3), transient=round(.012+.002*k,4),
                     decay=round(p["decay"]+.21,3))
        elif kind == "prop":
            p.update(material=("matte","foam","lacquer","fabric","softlight")[k],
                     trim=round(.28+.07*k,3), contour=round(.09+.015*k,3))
        row["revision"] = 2
    for row in rows:
        if row["kind"] != "combo":
            continue
        p = row["params"]
        elapsed=0.
        tracks=[]
        for clip_id, weight in zip(p["clips"],p["weights"]):
            frames=indexed[clip_id]["params"]["tracks"]
            tracks.extend(dict(frame,t=round(elapsed+frame["t"]*weight,5)) for frame in frames[:-1])
            elapsed+=weight
        tracks.append(dict(frames[-1],t=1))
        if any(a["t"]>=b["t"] for a,b in pairwise(tracks)):
            raise ValueError(f"V2 combination has unordered keys: {row['id']}")
        p.update(tracks=tracks,loop="composite_anticipate_recover",foot_policy="child_clip")
    return rows
