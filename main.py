#!/usr/bin/env python3
"""Estimate PV energy from timestamped irradiance samples."""
import argparse,csv,json,math,sys
from datetime import datetime
from pathlib import Path
from collections import defaultdict

def estimate(rows,capacity_kwp,performance_ratio):
    if not math.isfinite(capacity_kwp) or capacity_kwp<=0: raise ValueError("capacity must be positive and finite")
    if not math.isfinite(performance_ratio) or not 0<performance_ratio<=1: raise ValueError("performance ratio must be in (0, 1]")
    samples=[]
    for line,row in enumerate(rows,2):
        try:
            stamp=(row["timestamp"] or "").replace("Z","+00:00")
            when=datetime.fromisoformat(stamp); ghi=float(row["ghi_w_m2"])
            if not math.isfinite(ghi) or ghi<0: raise ValueError("irradiance must be finite and non-negative")
            samples.append((when,ghi))
        except (KeyError,TypeError,ValueError) as exc: raise ValueError(f"row {line}: {exc}") from exc
    if len(samples)<2: raise ValueError("at least two samples are required")
    samples.sort(key=lambda x:x[0])
    daily=defaultdict(float); total=0.0
    for (t1,g1),(t2,g2) in zip(samples,samples[1:]):
        seconds=(t2-t1).total_seconds()
        if seconds<=0: raise ValueError("timestamps must be strictly increasing")
        hours=seconds/3600
        energy=((g1+g2)/2/1000)*capacity_kwp*performance_ratio*hours
        daily[t1.date().isoformat()]+=energy; total+=energy
    return {"total_kwh":round(total,6),"daily_kwh":{k:round(v,6) for k,v in sorted(daily.items())},"samples":len(samples),"capacity_kwp":capacity_kwp,"performance_ratio":performance_ratio}

def self_test():
    rows=[{"timestamp":"2026-06-01T10:00:00Z","ghi_w_m2":"500"},{"timestamp":"2026-06-01T11:00:00Z","ghi_w_m2":"500"}]
    result=estimate(rows,2,0.8)
    assert abs(result["total_kwh"]-0.8)<1e-9
    print("SolarCalc self-test: OK")

def main():
    ap=argparse.ArgumentParser(description="Estimate PV energy from irradiance samples.")
    ap.add_argument("file",nargs="?",type=Path); ap.add_argument("--capacity-kwp",type=float); ap.add_argument("--performance-ratio",type=float,default=0.8)
    ap.add_argument("--json",action="store_true"); ap.add_argument("--self-test",action="store_true")
    a=ap.parse_args()
    if a.self_test: self_test(); return 0
    if not a.file or a.capacity_kwp is None: ap.error("CSV file and --capacity-kwp are required")
    try:
        with a.file.open(newline="",encoding="utf-8-sig") as f:
            reader=csv.DictReader(f)
            if not reader.fieldnames or not {"timestamp","ghi_w_m2"}.issubset(reader.fieldnames): raise ValueError("CSV needs timestamp,ghi_w_m2 columns")
            result=estimate(reader,a.capacity_kwp,a.performance_ratio)
    except (OSError,UnicodeError,ValueError,csv.Error) as exc: print(exc,file=sys.stderr); return 2
    print(json.dumps(result,indent=2) if a.json else f"Estimated energy: {result['total_kwh']:.3f} kWh")
    return 0
if __name__=="__main__": raise SystemExit(main())
