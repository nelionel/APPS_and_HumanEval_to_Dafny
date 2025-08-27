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
        _SRC = "n = int(input())\nseq = sorted(list(map(int, input().split())))\n\n#Left (inc), Right(exc), bit to check, value to add \nqueue = [(0,n,30,0)]\nbest = 2 ** 30\nwhile queue:\n    l, r, b, v = queue.pop()\n    if b >= 0:\n        mask = 1 << b\n        \n        if not mask & seq[l] and mask & seq[r - 1]:\n            for i in range(l, r):\n                if mask & seq[i]:\n                    queue.append((l,i,b - 1, v + mask))\n                    queue.append((i,r,b - 1, v + mask))\n                    break\n        else:\n            queue.append((l, r, b - 1, v))\n    else:\n        best = min(best, v)\n        \nprint(best)\n"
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
