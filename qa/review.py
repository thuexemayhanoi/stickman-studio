"""Validate a reviewer-authored scorecard; never triggers rendering or publishing."""
from __future__ import annotations
import argparse,json,math
from pathlib import Path
from statistics import mean

CRITERIA=("character_design","motion_naturalness","sport_presentation","physics_contact",
          "camera_composition","visual_effects","sound","pacing","phone_legibility","originality")

def evaluate(review,technical):
    if technical.get('status')!='TECHNICAL_PASS' or review.get('sha256')!=technical.get('sha256'):
        raise ValueError('Human review must match the tested export exactly')
    if not all(isinstance(review.get(field),str) and review[field].strip() for field in ('reviewer','device','date')):
        raise ValueError('Record reviewer, device and date')
    scores=review.get('scores',{})
    if set(scores)!=set(CRITERIA):
        raise ValueError('Every rubric criterion must have one score')
    vals=[]
    for criterion in CRITERIA:
        note=scores[criterion]
        val=note.get('score')
        if type(val) not in (float,int) or not math.isfinite(val) or not 0<=val<=10 or not str(note.get('reason','')).strip():
            raise ValueError(f'{criterion}: requires a finite 0–10 score and reason')
        vals.append(val)
    avg=mean(vals)
    return {'scope':'HUMAN_REVIEW', 'status':'MEETS_RUBRIC' if avg>=7.5 and min(vals)>=6 else 'NEEDS_REVISION',
            'average':avg,'minimum':min(vals),'sha256':review['sha256'],'owner_approval':False}

def main():
    p=argparse.ArgumentParser()
    p.add_argument('review',type=Path)
    p.add_argument('technical',type=Path)
    s=p.parse_args()
    print(json.dumps(evaluate(json.loads(s.review.read_text()),json.loads(s.technical.read_text())),indent=2))
if __name__=='__main__':main()
