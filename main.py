import os

# The shipped one-liner: top 3 largest subdirectories of the current directory,
# ranked by total size (recursive), with human-readable sizes.
LINE = "print('\\n'.join(f'{s/1024:.1f} KB  {d}' for s, d in sorted(((sum(p.stat().st_size for p in d.rglob('*') if p.is_file()), str(d)) for d in __import__('pathlib').Path('.').iterdir() if d.is_dir()), reverse=True)[:3]))"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
# Gate guard: the entry must be one line of 1-500 chars, no trailing newline.
assert "\n" not in LINE and 1 <= len(LINE) <= 500, "entry line violates the gate"
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
