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
        _SRC = "(a, b), x, y = list(map(int, input().split())), [], 0\n\ndef bin(s):\n    return str(s) if s <= 1 else bin(s >> 1) + str(s & 1)\n\ndef lowbit(s):\n    return int('1' + bin(s).split('1')[-1], 2)\n\nfor i in reversed(range(b + 1)):\n    if y == a:\n        break\n    if a >= y + lowbit(i):\n        x.append(i) \n        y += lowbit(i)\n\nif y == a:\n    print( len(x) )\n    print( ' '.join(str(i) for i in x) )\nelse:\n    print( -1 )"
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
