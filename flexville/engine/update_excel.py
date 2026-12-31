#!/usr/bin/env python3
"""Sync manifest.csv into Zippy-Assets-2500.xlsx preserving formulas (Totals COUNTIFS untouched).
Assets columns: G Status, H Source, I File path, J Auto, K Human (blank), L Evidence, N SHA256, P QA gate."""
import csv, os, shutil, sys
import openpyxl
ROOT="/home/hatch/workspace/zippy-flexville"
src=os.path.join(ROOT,"pack/Zippy-Assets-2500.xlsx")
dst=os.path.join(ROOT,"flexville/Zippy-Assets-2500.xlsx")
man=list(csv.DictReader(open(os.path.join(ROOT,"flexville/assets/manifest.csv"))))
by={m["id"]:m for m in man}
shutil.copy(src,dst)
wb=openpyxl.load_workbook(dst)
ws=wb["Assets"]; updated=0
for row in ws.iter_rows(min_row=2):
    aid=row[0].value; m=by.get(aid)
    if not m: continue
    row[6].value="MACHINE_OK" if m["status"].startswith("MACHINE") else "HOLD"
    row[7].value=m["source"]+" | "+m["license"]
    row[8].value=m["path"].replace("flexville/","",1)
    row[9].value=float(m["auto"]); row[10].value=None  # human blank WAITING_REVIEW
    row[11].value=m["evidence"]+" | human: WAITING_REVIEW"
    row[13].value=m["sha256"]
    row[15].value="WAITING_REVIEW"  # not PASS until human >=7 too
    updated+=1
wb.save(dst)
# verify formulas preserved + reopen count
wb2=openpyxl.load_workbook(dst)
print("updated",updated,"Totals D2 formula:",wb2["Totals"]["D2"].value)
print(dst,os.path.getsize(dst))
