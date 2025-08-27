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
        _SRC = "def dp():\n\tdparr = [0] * len(sections)\n\tfor i in range(len(sections) - 1, -1, -1):\n\t\t_, curend, curcomfort = sections[i]\n\t\tnextsection = i + 1\n\t\ttry:\n\t\t\twhile sections[nextsection][0] <= curend:\n\t\t\t\tnextsection += 1\n\t\texcept IndexError:\n\t\t\t# Loop til end\n\t\t\tinc = curcomfort\n\t\telse:\n\t\t\tinc = curcomfort + dparr[nextsection]\n\t\texc = 0 if i == len(sections) - 1 else dparr[i + 1]\n\t\tdparr[i] = max(inc, exc)\n\treturn dparr[0]\n\n\nn = int(input())\nzs = list(map(int, input().split()))\nsections = []\nseenstartz = set()\nfirst = {z: i for i, z in reversed(list(enumerate(zs)))}\nlast = {z: i for i, z in enumerate(zs)}\nfor start, z in enumerate(zs):\n\tif z in seenstartz:\n\t\tcontinue\n\tseenstartz.add(z)\n\tend = last[z]\n\tcomfort = 0\n\ti = start\n\twhile i <= end:\n\t\tif first[zs[i]] < start:\n\t\t\tbreak\n\t\tif i == last[zs[i]]:\n\t\t\tcomfort ^= zs[i]\n\t\tend = max(end, last[zs[i]])\n\t\ti += 1\n\telse:\n\t\tsections.append((start, end, comfort))\n\nans = dp()\nprint(ans)\n"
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
