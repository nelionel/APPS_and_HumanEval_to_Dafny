import sys, os, math
from io import StringIO

def solve(stdin_input: str) -> str:
    _old_stdin = sys.stdin
    _old_stdout = sys.stdout
    _buf = stdin_input if isinstance(stdin_input, str) else str(stdin_input)
    if not _buf.endswith('\n'): _buf = _buf + '\n'
    sys.stdin = StringIO(_buf)
    sys.stdout = StringIO()
    try:
        _SRC = "__author__ = \"runekri3\"\n\nstairs_amount = int(input())\nstair_heights = list(map(int, input().split()))\nboxes_amount = int(input())\nboxes = []\nfor _ in range(boxes_amount):\n    boxes.append(list(map(int, input().split())))\n\nfor width, height in boxes:\n    box_bottom = max(stair_heights[0], stair_heights[width - 1])\n    print(box_bottom)\n    stair_heights[0] = box_bottom + height\n"
        _env = {'__name__': '__main__'}
        try:
            exec(compile(_SRC, '<apps_solution>', 'exec'), _env)
        except SystemExit:
            pass
        return sys.stdout.getvalue()
    except Exception:
        return sys.stdout.getvalue()
    finally:
        sys.stdin = _old_stdin
        sys.stdout = _old_stdout
