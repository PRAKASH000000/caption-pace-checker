# Caption Pace Checker

Free, original tool by **Mr.Prakash** for short-form creators.

AI caption tools in late 2026 produce word-level timestamps in seconds — but a
caption nobody can finish reading still loses the viewer. This tool checks an
SRT file for **reading pace** and repairs it:

- flags cues above a chars-per-second limit (default 17, good for Shorts/Reels)
- flags lines longer than 42 characters and cues shorter than 0.8s
- `--fix` / "Download fixed SRT" splits long cues at word boundaries, sharing
  the original timing in proportion to length — no timing is invented
- English and Tamil friendly (counts Unicode characters, not bytes)
- runs fully offline / in-browser; nothing is uploaded

## Use it in the browser
Open `index.html` (or the GitHub Pages version), paste an SRT, check, download.

## Use it on the command line
```bash
python3 caption_pace.py examples/demo.srt          # report
python3 caption_pace.py examples/demo.srt --fix > fixed.srt
python3 caption_pace.py captions.srt --max-cps 20 --max-line 38
```

## Why it exists
Researched 28 Dec 2026: word-by-word AI captions, hook captions and one-click
SRT/VTT conversion were the December 2026 caption-tool headlines, yet reading
speed is still left to the creator. This fills that gap for free, instead of
another paid caption suite. It is an original implementation; no third-party
code or assets are included.

More from the creator: [Mr.Prakash on YouTube](https://www.youtube.com/@mr.prakash-foryou) ·
[Mr.Prakash - Tamil](https://www.youtube.com/@mr.prakash-foryou-tamil) ·
[creator tools on Gumroad](https://prakashfire4.gumroad.com) (own products, disclosed).
No income or growth guarantees.

MIT licence — see `LICENSE`.
