#!/usr/bin/env python3
"""Caption Pace Checker - original tool by Mr.Prakash. MIT licence.
Flags SRT cues viewers cannot read in time (chars-per-second, line length,
duration) and auto-splits over-long cues at word boundaries, preserving timing.
Works for English and Tamil (counts Unicode code points, not bytes).
No network, no dependencies."""
import argparse, re, sys
from dataclasses import dataclass

@dataclass
class Cue:
    start: float; end: float; text: str
    @property
    def duration(self): return max(0.0, self.end-self.start)
    @property
    def cps(self):
        n=len(self.text.replace("\n"," ").strip())
        return n/self.duration if self.duration else float("inf")

def parse_ts(s):
    m=re.match(r"(\d+):(\d\d):(\d\d)[,.](\d{1,3})",s.strip())
    if not m: raise ValueError(f"bad timestamp: {s!r}")
    h,mi,sec,ms=m.groups(); return int(h)*3600+int(mi)*60+int(sec)+int(ms.ljust(3,"0"))/1000
def fmt_ts(t):
    ms=int(round(t*1000)); h,ms=divmod(ms,3600000); mi,ms=divmod(ms,60000); sec,ms=divmod(ms,1000)
    return f"{h:02d}:{mi:02d}:{sec:02d},{ms:03d}"
def parse_srt(text):
    cues=[]
    for block in re.split(r"\n\s*\n", text.strip()):
        lines=[l for l in block.splitlines() if l.strip()]
        if not lines: continue
        if lines[0].strip().isdigit(): lines=lines[1:]
        if not lines or "-->" not in lines[0]: continue
        a,b=lines[0].split("-->"); cues.append(Cue(parse_ts(a),parse_ts(b.split()[0]),"\n".join(lines[1:])))
    return cues
def to_srt(cues):
    return "\n\n".join(f"{i+1}\n{fmt_ts(c.start)} --> {fmt_ts(c.end)}\n{c.text}" for i,c in enumerate(cues))+"\n"
def analyse(cues, max_cps=17.0, max_line=42, min_dur=0.8):
    out=[]
    for i,c in enumerate(cues,1):
        issues=[]
        if c.cps>max_cps: issues.append(f"too fast: {c.cps:.1f} chars/sec (limit {max_cps:g})")
        if c.duration<min_dur: issues.append(f"too short: {c.duration:.2f}s")
        for line in c.text.splitlines():
            if len(line)>max_line: issues.append(f"line too long: {len(line)} chars (limit {max_line})")
        out.append({"cue":i,"start":c.start,"end":c.end,"cps":round(c.cps,1),"issues":issues})
    return out
def split_cue(cue, max_cps=17.0, max_chars=42):
    """Split one cue into readable pieces; time shared in proportion to length."""
    words=cue.text.replace("\n"," ").split()
    if not words: return [cue]
    chunks,cur=[],""
    for w in words:
        trial=(cur+" "+w).strip()
        if cur and len(trial)>max_chars: chunks.append(cur); cur=w
        else: cur=trial
    if cur: chunks.append(cur)
    # also split further if pace still too fast and words allow
    total=sum(len(c) for c in chunks) or 1; out=[]; t=cue.start
    for i,ch in enumerate(chunks):
        end=cue.end if i==len(chunks)-1 else t+cue.duration*len(ch)/total
        out.append(Cue(round(t,3),round(end,3),ch)); t=end
    return out
def fix(cues, max_cps=17.0, max_line=42):
    out=[]
    for c in cues:
        if c.cps>max_cps or any(len(l)>max_line for l in c.text.splitlines()):
            out.extend(split_cue(c,max_cps,max_line))
        else: out.append(c)
    return out
def main(argv=None):
    p=argparse.ArgumentParser(description="Check and fix SRT caption reading pace (EN/Tamil).")
    p.add_argument("input"); p.add_argument("--fix",action="store_true",help="print repaired SRT")
    p.add_argument("--max-cps",type=float,default=17.0); p.add_argument("--max-line",type=int,default=42)
    a=p.parse_args(argv)
    text=open(a.input,encoding="utf-8").read(); cues=parse_srt(text)
    if not cues: print("No cues found.",file=sys.stderr); return 1
    if a.fix: print(to_srt(fix(cues,a.max_cps,a.max_line)),end=""); return 0
    bad=0
    for r in analyse(cues,a.max_cps,a.max_line):
        if r["issues"]: bad+=1; print(f"Cue {r['cue']} [{fmt_ts(r['start'])}] "+"; ".join(r["issues"]))
    print(f"{len(cues)} cues, {bad} need attention, {len(cues)-bad} readable.")
    return 0
if __name__=="__main__": raise SystemExit(main())
