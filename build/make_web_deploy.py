"""Assemble a clean, ready-to-host folder for the web (SDL) build.

GitHub Pages serves docs/ directly. For any other static host (S3, an internal
web server, Cloudflare/Vercel, etc.), this copies only the files the page loads
into dist/web-deploy/, leaving out the README screenshots and docs/README.md.

Run after the docs/ WAD is rebuilt:  python build/make_web_deploy.py
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, "docs")
OUT = os.path.join(ROOT, "dist", "web-deploy")

FILES = ["index.html", "index.js", "index.wasm", "index.data", "token-doom.wad"]


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    total = 0
    for fn in FILES:
        src = os.path.join(SRC, fn)
        if not os.path.exists(src):
            raise SystemExit(f"missing {src} - rebuild the docs/ WAD first")
        shutil.copy2(src, os.path.join(OUT, fn))
        size = os.path.getsize(src)
        total += size
        print(f"  {fn:18} {size/1024:8.0f} KiB")
    print(f"Wrote {OUT} ({total/1024/1024:.1f} MB total)")


if __name__ == "__main__":
    main()
