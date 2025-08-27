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
        _SRC = "3\n\ndef readln(): return tuple(map(int, input().split()))\n\nn, = readln()\nans = []\nfor x, y in sorted([readln() for _ in range(n)], key=lambda x: abs(x[0]) + abs(x[1])):\n    if x > 0:\n        ans.append('1 %d R' % x)\n    if x < 0:\n        ans.append('1 %d L' % -x)\n    if y > 0:\n        ans.append('1 %d U' % y)\n    if y < 0:\n        ans.append('1 %d D' % -y)\n    ans.append('2')\n    if x > 0:\n        ans.append('1 %d L' % x)\n    if x < 0:\n        ans.append('1 %d R' % -x)\n    if y > 0:\n        ans.append('1 %d D' % y)\n    if y < 0:\n        ans.append('1 %d U' % -y)\n    ans.append('3')\nprint(len(ans))\nprint('\\n'.join(ans))\n"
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
