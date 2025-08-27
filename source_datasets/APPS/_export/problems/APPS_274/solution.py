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
        _SRC = "n = int(input())\nx = input()\nd = [0] * n\ncd = 0\nxp = []\nfor i in range(n):\n\tif x[i] == '[':\n\t\td[i] = cd\n\t\tcd = cd + 1\n\telse:\n\t\tcd = cd - 1\n\t\td[i] = cd\nfor i in range(n-1):\n\txp.append((x[i], d[i]))\n\tif x[i] == '[' and x[i+1] == ']':\n\t\txp.extend([(' ', d[i]), (' ', d[i]), (' ', d[i])])\nxp.append((x[n-1], d[n-1]))\nmd = max(d)\nh = md * 2 + 3\nres = []\nfor i in range(h):\n\tl = [' ' for j in xp]\n\tres.append(l)\nfor i in range(len(xp)):\n\tfor j in range(h):\n\t\tif xp[i][0] == '[' and j > xp[i][1] and j < h - xp[i][1] - 1:\n\t\t\tres[j][i] = '|'\n\t\telif xp[i][0] == ']' and j > xp[i][1] and j < h - xp[i][1] - 1:\n\t\t\tres[j][i] = '|'\n\t\telif xp[i][0] == '[' and (j == xp[i][1] or j == h - xp[i][1] - 1):\n\t\t\tres[j][i] = '+'\n\t\t\tres[j][i+1] = '-'\n\t\telif xp[i][0] == ']' and (j == xp[i][1] or j == h - xp[i][1] - 1):\n\t\t\tres[j][i] = '+'\n\t\t\tres[j][i-1] = '-'\n\nfor i in range(h):\n\tprint(''.join(res[i]))\n\n"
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
