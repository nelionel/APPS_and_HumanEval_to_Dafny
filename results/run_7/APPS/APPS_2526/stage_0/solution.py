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
        _SRC = "def main():\n    X, Y, A, B, C = list(map(int, input().split()))\n    p = list(map(int, input().split()))\n    q = list(map(int, input().split()))\n    r = list(map(int, input().split()))\n    p.sort(reverse=True); q.sort(reverse=True); r.sort()\n\n    p = p[:X]\n    q = q[:Y]\n    s = p + q\n    s.sort()\n\n    rtmp = r.pop()\n    for i in range(len(s)):\n        if s[i] < rtmp:\n            s[i] = rtmp\n            if len(r) == 0:\n                break\n            rtmp = r.pop()\n        else:\n            break\n    ans = sum(s)\n    print(ans)\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
