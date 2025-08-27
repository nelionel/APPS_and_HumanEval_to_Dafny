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
        _SRC = "import sys\nimport numpy as np\n\nsr = lambda: sys.stdin.readline().rstrip()\nir = lambda: int(sr())\nlr = lambda: list(map(int, sr().split()))\n\n# \u4e8c\u5206\u63a2\u7d22\nN, K = lr()\nA = np.array(lr())\nF = np.array(lr())\nA.sort()\nF = np.sort(F)[::-1]\n\ndef check(x):\n    count = np.maximum(0, (A - (x // F))).sum()\n    return count <= K\n\nleft = 10 ** 12 # \u53ef\u80fd\nright = -1 # \u4e0d\u53ef\u80fd\nwhile left > right + 1:\n    mid = (left+right) // 2\n    if check(mid):\n        left = mid\n    else:\n        right = mid\n\nprint(left)\n# 51\n"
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
