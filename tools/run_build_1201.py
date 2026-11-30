"""2026-12-01 月城蘭花の脱退（11/30）に合わせて、アクスタ・アクキーの代表画像を5人で作り直す。

    GOODS_SRC="$PWD/tools/src/オンライン商品写真" uv run --with pillow python3 tools/run_build_1201.py out
    cp out/stand-main.webp out/charm-main.webp assets/img/goods/

並び・大きさは tools/run_build_online.py と同じで、RANA を抜いただけ。
アクキーの「All member」は商品そのもののデザインなので、そのまま入れている。
"""
import os
import sys

sys.argv = ["x", sys.argv[1] if len(sys.argv) > 1 else "out"]
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_images.py")).read())

STAND = f"{SRC}/アクスタ70"
CHARM = f"{SRC}/アクキー"
MEMBERS = {"ririho": "1.RIRIHO", "nanako": "2.NANAKO", "fuka": "3.FUKA", "hinata": "4.HINATA", "airi": "5.AIRI"}
ORDER = ["fuka", "airi", "nanako", "hinata", "ririho"]

grid([f"{STAND}/{MEMBERS[m]}" for m in ORDER], "stand-main.webp")
grid([f"{CHARM}/{MEMBERS[m]}" for m in ORDER] + [f"{CHARM}/7. All member.png"], "charm-main.webp", fill=0.88, shadow=False)
