"""共通の スタイル(shared.css)と しくみ(shared.js)を 3つのアプリの HTML に うめこむ。

アプリは HTML ファイル 1つで くばるので、CSS や JS を べつファイルにせず、
各 HTML の 目印から 目印までを shared.css / shared.js の 中身で おきかえる。
  - shared.css → <style> の さいしょの 目印の あいだ
  - shared.js  → <script> の さいしょの 目印の あいだ

つかいかた:
    python3 反映する.py

shared.css か shared.js を なおしたら、かならず これを 実行する。
各アプリの HTML の 目印の あいだは 直接 なおさない(つぎの 実行で 上書きされる)。
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
APP_DIR = HERE.parent
APPS = ["tankyu_notebook_2.html", "tankyu_theme_finder_1.html", "tankyu_teacher_view.html"]
BLOCKS = [
    # (うめこむ ファイル, はじまりの 目印, おわりの 目印)
    ("shared.css",
     "/* ==== 共通スタイル ここから(共通スタイル/shared.css から 自動で うめこみ。ここは 直接 なおさない) ==== */",
     "/* ==== 共通スタイル ここまで ==== */"),
    ("shared.js",
     "/* ==== 共通スクリプト ここから(共通スタイル/shared.js から 自動で うめこみ。ここは 直接 なおさない) ==== */",
     "/* ==== 共通スクリプト ここまで ==== */"),
]


def main():
    ok = True
    for name in APPS:
        path = APP_DIR / name
        html = original = path.read_text(encoding="utf-8")
        for src, start, end in BLOCKS:
            body = (HERE / src).read_text(encoding="utf-8").rstrip() + "\n"
            i, j = html.find(start), html.find(end)
            if i < 0 or j < i:
                print(f"✕ {name}: {src} の 目印が 見つからない。")
                ok = False
                continue
            html = html[: i + len(start)] + "\n" + body + html[j:]
        if html == original:
            print(f"・ {name}: かわりなし")
        else:
            path.write_text(html, encoding="utf-8")
            print(f"✓ {name}: 反映した")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
