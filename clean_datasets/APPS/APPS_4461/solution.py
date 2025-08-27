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
        _SRC = "H, W = map(int, input().split())\nans = float('inf')\nfor h in range(1,H):\n    S = [h * W]\n    w = W // 2\n    S += [(H-h) * w]\n    S += [(H-h) * (W-w)]\n    ans = min(ans,max(S)-min(S))\n\nfor h in range(1,H):\n    S = [h * W]\n    hb = (H-h) // 2\n    S += [hb * W]\n    S += [(H-h-hb) * W]\n    ans = min(ans,max(S)-min(S))\n\nfor w in range(1,W):\n    S = [H * w]\n    h = H // 2\n    S += [h * (W-w)]\n    S += [(H-h) * (W-w)]\n    ans = min(ans,max(S)-min(S))\n\nfor w in range(1,W):\n    S = [w * H]\n    wb = (W-w) // 2\n    S += [wb * H]\n    S += [(W-w-wb) * H]\n    ans = min(ans,max(S)-min(S))\n\nprint(ans)"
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
