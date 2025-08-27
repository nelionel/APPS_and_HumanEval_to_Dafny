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
        _SRC = "def main():\n    n, m = list(map(int, input().split()))\n\n    p_words = set()\n    e_words = set()\n\n    for _ in range(n):\n        p_words.add(input())\n    for _ in range(m):\n        e_words.add(input())\n\n    common = p_words & e_words\n\n    p_words -= common\n    e_words -= common\n\n    we_win = False\n    p_turn = True\n\n    a, b, c = len(p_words), len(e_words), len(common)\n\n    while True:\n        if c > 0:\n            c -= 1\n        else:\n            if p_turn:\n                if a == 0:\n                    we_win = False\n                    break\n                else:\n                    a -= 1\n            else:\n                if b == 0:\n                    we_win = True\n                    break\n                else:\n                    b -= 1\n\n        p_turn = not p_turn\n\n    print(\"YES\" if we_win else \"NO\")\n\nmain()\n"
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
