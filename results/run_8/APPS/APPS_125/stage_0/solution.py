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
        _SRC = "lanes = []\n\nfor i in range(4):\n    lanes.append(list(map(int, input().split())))\n\nlanes.extend(lanes)\n\nfor i in range(4):\n    ln = lanes[i]\n    if (ln[3] and (ln[0] or ln[1] or ln[2])) or \\\n            (ln[0] and lanes[i + 3][3]) or \\\n            (ln[1] and lanes[i + 2][3]) or \\\n            (ln[2] and lanes[i + 1][3]):\n        print('YES')\n        break\nelse:\n    print('NO')"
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
