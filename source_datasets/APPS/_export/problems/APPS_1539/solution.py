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
        _SRC = "from collections import defaultdict\n\n\ndef main():\n    n = int(input())\n    hh = list(map(int, input().split()))\n    ee = list(map(int, input().split()))\n    dd = defaultdict(set)\n    for i, h in enumerate(hh):\n        dd[h].add(i)\n    idx = sorted(list(range(n)), key=ee.__getitem__, reverse=True)\n    res = 0\n    for h, s in list(dd.items()):\n        x = sum(ee[i] for i in s)\n        le = len(s) - 1\n        if le:\n            for i in idx:\n                if hh[i] < h and i not in s:\n                    x += ee[i]\n                    le -= 1\n                    if not le:\n                        break\n        if res < x:\n            res = x\n    print(sum(ee) - res)\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
