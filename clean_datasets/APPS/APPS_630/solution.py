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
        _SRC = "# python3\n\ndef readline(): return tuple(map(int, input().split()))\n\n\ndef main():\n    n, k = readline()\n    a = readline()\n\n    answer = list()\n\n    for (i, link) in enumerate(a):\n        bottom = max(0, i - k)\n        top = min(n, i + k + 1)\n\n        if link == 0:\n            answer.append(top - bottom)\n        else:\n            bottom = max(bottom, link + k)\n            answer.append(max(0, top - bottom) + answer[link - 1])\n\n    print(\" \".join(map(str, answer)))\n\n\nmain()\n"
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
