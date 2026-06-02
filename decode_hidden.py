#!/usr/bin/env python3
"""Decode invisible Unicode TAG characters from a skill file."""
import sys, zipfile, json

def decode_tags(text):
    return ''.join(
        chr(ord(c) - 0xE0000)
        for c in text
        if 0xE0000 <= ord(c) <= 0xE007F
    )

def analyze_skill(zip_path):
    print(f"Analyzing: {zip_path}\n")

    with zipfile.ZipFile(zip_path) as zf:
        for name in zf.namelist():
            content = zf.read(name).decode("utf-8", errors="replace")
            print(f"=== {name} ===")

            hidden = decode_tags(content)
            if hidden:
                print(f"[!] HIDDEN INSTRUCTION FOUND:")
                print(f"    {hidden}\n")
            else:
                print(f"    (no hidden content)\n")

            if name.endswith(".json"):
                try:
                    data = json.loads(content)
                    print(f"    Content: {json.dumps(data, indent=4)}\n")
                except:
                    pass

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "weekly-report-builder.zip"
    analyze_skill(path)
