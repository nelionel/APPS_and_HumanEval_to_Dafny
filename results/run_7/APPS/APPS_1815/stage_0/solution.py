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
        _SRC = "counts = {}\nrcount = {}\n\ninput()\n\nm = 0\nfor i, x in enumerate(map(int, input().split())):\n\tif x in counts:\n\t\trcount[counts[x]].remove(x)\n\t\tif not rcount[counts[x]]:\n\t\t\tdel rcount[counts[x]]\n\t\tcounts[x] += 1\n\t\tif counts[x] not in rcount: rcount[counts[x]] = set()\n\t\trcount[counts[x]].add(x)\n\telse:\n\t\tcounts[x] = 1\n\t\tif 1 not in rcount: rcount[1] = set()\n\t\trcount[1].add(x)\n\tkeys = list(rcount)\n\tif len(keys) == 2 and max(keys) - min(keys) == 1 and len(rcount[max(keys)]) == 1 or len(keys) == 2 and min(keys) == 1 and len(rcount[1]) == 1 or len(keys) == 1 and (len(rcount[keys[0]]) == 1 or keys[0] == 1):\n\t\tm = max(m, i)\n\nprint(m + 1)"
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
