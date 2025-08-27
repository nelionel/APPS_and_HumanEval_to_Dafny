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
        _SRC = "3\n# Copyright (C) 2017 Sayutin Dmitry.\n#\n# This program is free software; you can redistribute it and/or\n# modify it under the terms of the GNU General Public License as\n# published by the Free Software Foundation; version 3\n#\n# This program is distributed in the hope that it will be useful,\n# but WITHOUT ANY WARRANTY; without even the implied warranty of\n# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the\n# GNU General Public License for more details.\n#\n# You should have received a copy of the GNU General Public License\n# along with this program; If not, see <http://www.gnu.org/licenses/>.\n\ndef solve(a, l):\n    if l == 0:\n        return 0\n\n    if l == 1:\n        return a[0]\n    \n    k = 0\n    while (2 ** k) < l:\n        k += 1\n    \n    return min(a[k], a[k - 1] + solve(a, l - (2 ** (k - 1))))\n    \n\ndef main():\n    n, l = list(map(int, input().split()))\n    a = list(map(int, input().split()))\n\n    for i in range(n - 2, -1, -1):\n        if a[i] > a[i + 1]:\n            a[i] = a[i + 1]\n    \n    for i in range(1, n):\n        if a[i] > 2 * a[i - 1]:\n            a[i] = 2 * a[i - 1]\n\n    while len(a) < 35:\n        a.append(2 * a[len(a) - 1])\n\n    #print(a)\n\n    print(solve(a, l))\n            \nmain()\n"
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
