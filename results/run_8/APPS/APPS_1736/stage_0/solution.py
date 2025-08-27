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
        _SRC = "\nl = 0\nr = -1\nsegL, time = [int(x) for x in input().split()]\na = [int(x) for x in input().split()]\nsegSum = 0\nsegments = []\n\n##while r < segL-1:\t\n##    r += 1\n##    segSum += a[r]\n##    if segSum == time:\n##        segments.append(r+1-l)\n##    elif segSum > time:\n##        segments.append(r-l)\n##        while segSum > time or l < r:\n##            # Shifting l to the right\n##            # until reaching next suitable segment sum\n##            segSum -= a[l]\n##            l += 1\n##        #segments.append(r+1-l)\n##\n##[1,2,5,3,7,4,5]\n\nwhile r < segL-1:\n    r += 1\n    segSum += a[r]\n    if segSum == time:\n        segments.append(r+1-l)\n        segSum -= a[l]\n        l += 1\n    elif segSum > time:\n        segments.append(r-l)\n        while segSum >= time:\n            segSum -= a[l]\n            l += 1\nelse:\n    segments.append(r+1-l)\n\nprint(max(segments))\n"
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
