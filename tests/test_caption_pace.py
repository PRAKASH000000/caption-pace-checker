import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from caption_pace import parse_srt, analyse, fix, to_srt, fmt_ts, parse_ts

DEMO = pathlib.Path(__file__).resolve().parents[1].joinpath("examples/demo.srt").read_text(encoding="utf-8")

def test_parse():
    cues = parse_srt(DEMO); assert len(cues) == 3 and cues[0].start == 0 and abs(cues[0].end-1.2) < 1e-9
def test_flags_fast_cue_only():
    rows = analyse(parse_srt(DEMO)); assert rows[0]["issues"] and not rows[1]["issues"]
def test_fix_splits_and_keeps_window():
    fixed = fix(parse_srt(DEMO)); assert len(fixed) > 3
    assert fixed[0].start == 0 and all(c.end <= 1.2+1e-9 for c in fixed if c.start < 1.2)
    assert all(len(l) <= 42 for c in fixed for l in c.text.splitlines())
def test_roundtrip_timestamps():
    assert fmt_ts(parse_ts("01:02:03,456")) == "01:02:03,456"
def test_tamil_counted_as_characters():
    cues = parse_srt(DEMO); assert cues[2].cps < 17
def test_output_is_valid_srt():
    assert len(parse_srt(to_srt(fix(parse_srt(DEMO))))) >= 3
