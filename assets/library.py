"""Load, validate and sample original Stickman Studio assets."""
from __future__ import annotations

from bisect import bisect_right
from collections import Counter
from functools import lru_cache
import json
from math import cos, isfinite, pi, sin, tau
from pathlib import Path
from random import Random

CATALOG = Path(__file__).with_name("catalog.json")
MOTION = frozenset({"basic_motion", "sport_motion", "combo"})
COUNTS = dict(character=12, basic_motion=40, sport_motion=80, combo=30, background=12,
              camera=10, vfx=25, sfx=40, prop=20)
CHANNELS = ("root_x", "root_y", "lean", "arm_l", "arm_r", "leg_l", "leg_r")
MIN_GAIN = 0.0
MAX_GAIN = .25


def validate_rows(rows, require_complete=True):
    indexed = {}
    for row in rows:
        aid = row["id"]
        kind = row["kind"]
        if aid in indexed or kind not in COUNTS:
            raise ValueError(f"duplicate or invalid asset: {aid}")
        if any(not row.get(k) for k in ("name", "tags", "license", "source", "params")):
            raise ValueError(f"missing provenance or payload: {aid}")
        payload = row["params"]
        if kind in MOTION:
            if not .1 <= payload["duration"] <= 10 or payload["ease"] not in {"smooth", "sine", "cubic", "linear"}:
                raise ValueError(f"invalid timing: {aid}")
            frames = payload["tracks"]
            times = [frame["t"] for frame in frames]
            if len(times) < 2 or times[0] != 0 or times[-1] != 1 or any(a >= b for a,b in zip(times,times[1:])):
                raise ValueError(f"nonsequential track: {aid}")
            if any(not isfinite(frame[c]) for frame in frames for c in CHANNELS):
                raise ValueError(f"invalid keyframe: {aid}")
        if kind == "sfx":
            if payload["wave"] not in {"sine","triangle","noise","square"} or not MIN_GAIN < payload["gain"] <= MAX_GAIN:
                raise ValueError(f"invalid audio definition: {aid}")
            if not .02 <= payload["duration"] <= 1 or not 25 <= payload["frequency"] <= 16000:
                raise ValueError(f"invalid audio timing/frequency: {aid}")
        indexed[aid] = row
    for row in indexed.values():
        if row["kind"] == "combo":
            children = row["params"]["clips"]
            weights = row["params"]["weights"]
            if len(children) != len(weights) or abs(sum(weights)-1) > .0001 or min(weights) <= 0:
                raise ValueError(f"invalid combo weights: {row['id']}")
            if any(x not in indexed or indexed[x]["kind"] not in MOTION-{"combo"} for x in children):
                raise ValueError(f"invalid detachable combo clip: {row['id']}")
    if require_complete and dict(Counter(r["kind"] for r in indexed.values())) != COUNTS:
        raise ValueError("catalog does not meet project asset inventory")
    return indexed


@lru_cache(maxsize=4)
def load_catalog(path=CATALOG):
    path = Path(path)
    document = json.loads(path.read_text(encoding="utf-8"))
    if document.get("schema_version") != 1:
        raise ValueError(f"unsupported asset schema: {path}")
    return validate_rows(document["assets"], require_complete=path.resolve()==CATALOG.resolve())


def by_kind(catalog, kind):
    return sorted((row for row in catalog.values() if row["kind"] == kind), key=lambda row: row["id"])


def eased(u, ease):
    if ease == "smooth":
        return u*u*(3-2*u)
    if ease == "sine":
        return (.5-.5*cos(pi*u))
    if ease == "cubic":
        return 4*u**3 if u <= .5 else 1-(-2*u+2)**3/2
    return u


def sample_motion(asset, phase):
    payload = asset["params"]
    if asset["kind"] not in MOTION:
        raise ValueError(f"not a motion: {asset['id']}")
    frames = payload["tracks"]
    t = max(0., min(1., float(phase)))
    if t == 1:
        return {field:frames[-1][field] for field in CHANNELS}
    i = bisect_right([f["t"] for f in frames], t)-1
    begin,end = frames[i:i+2]
    u = eased((t-begin["t"])/(end["t"]-begin["t"]),payload["ease"])
    return {k:begin[k]+u*(end[k]-begin[k]) for k in CHANNELS}


def synthesize(asset, sample_rate=48000):
    """Deterministic mono PCM floats, with no voice, samples, or external assets."""
    payload = asset["params"]
    if asset["kind"] != "sfx":
        raise ValueError(f"not a sound: {asset['id']}")
    rng = Random(payload["seed"])
    count = round(payload["duration"]*sample_rate)
    recent = 0.
    phase = 0.
    body_phase = 0.
    attack_seconds = payload.get("attack", .007)
    result = []
    for i in range(count):
        u = i/max(count-1,1)
        frequency = payload["frequency"]*(1-u)+payload["end_frequency"]*u
        phase = (phase + frequency/sample_rate) % 1
        body_phase = (body_phase + min(130.,frequency*.57)/sample_rate) % 1
        wave = payload["wave"]
        if wave == "triangle":
            sample = 1-4*abs(phase-.5)
        elif wave == "noise":
            coefficient = min(.9,max(.025,frequency/3000))
            recent = (1-coefficient)*recent+coefficient*rng.uniform(-1,1)
            sample = recent*2
        elif wave == "square":
            # Band-limited harmonic approximation, not a discontinuous pulse.
            sample = .8*(sin(phase*2*pi)+sin(phase*6*pi)/3+sin(phase*10*pi)/5)
        else:
            sample = sin(phase*2*pi)
        attack = eased(min(1.,i/max(1,attack_seconds*sample_rate)),"smooth")
        body = payload.get("body_mix",0.)
        overtone = payload.get("overtone",0.)
        if payload.get("transient",0.) > 0:
            emphasis = max(0.,1-i/(sample_rate*payload["transient"]))
        else:
            emphasis = 0.
        sample = sample*(1-body-overtone) + body*sin(tau*body_phase)*(1-u)**2
        sample += overtone*(sin(tau*phase*2)+emphasis*sin(tau*phase*3))*.5
        result.append(sample*attack*(1-u)**payload["decay"]*payload["gain"])
    return result
