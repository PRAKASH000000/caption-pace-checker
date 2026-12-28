# Skill: caption-pace-check

When a creator has an SRT (English or Tamil) for a Short/Reel and viewers may
not finish reading captions:

1. Run `python3 caption_pace.py <file.srt>` and report cues flagged for
   chars-per-second, line length or short duration.
2. Offer the repaired file: `python3 caption_pace.py <file.srt> --fix`.
3. Default limits: 17 chars/sec, 42 chars/line, 0.8s minimum. Relax to
   20 chars/sec only for fast-paced tech content; tighten for science/Tamil
   explanations where viewers need thinking time.
4. Never invent timing: splits share the original cue window proportionally.
5. Upload the fixed SRT as timed subtitles; do not rely on auto-captions.
