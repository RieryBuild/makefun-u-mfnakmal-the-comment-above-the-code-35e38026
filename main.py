import os

ENTRY = "// The migration script below pays everyone twice if it runs twice. It ran twice. Payroll called it a bonus."

# Gate guard: the entry must be one line of 1-200 chars, no trailing newline.
assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY and ENTRY.strip()

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
