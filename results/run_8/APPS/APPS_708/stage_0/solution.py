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
        _SRC = "def main():\n\t(n, k) = (int(x) for x in input().split())\n\t(a, b, c, d) = (int(x) for x in input().split())\n\t(path1, path2) = solver(n, k, a, b, c, d)\n\tif path1 == None:\n\t\tprint(-1)\n\telse:\n\t\tfor x in path1:\n\t\t\tprint(x, end = ' ')\n\t\tprint()\n\t\tfor x in path2:\n\t\t\tprint(x, end = ' ')\n\ndef solver(n, k, a, b, c, d):\n\tif k <= n or n == 4:\n\t\treturn (None, None)\n\telse:\n\t\tpath1 = [a, c] + \\\n\t\t[i for i in range(1, n + 1) if i not in (a, b, c, d)] + \\\n\t\t[d, b]\n\t\tpath2 = [c, a] + \\\n\t\t[i for i in range(1, n + 1) if i not in (a, b, c, d)] + \\\n\t\t[b, d]\n\t\treturn (path1, path2)\n\nmain()\n#print(solver(7, 11, 2, 4, 7, 3))\n\n# def reorder(path, n, a, b, c, d):\n# \tfor i in range(len(path)):\n# \t\tif path[i] == a:\n# \t\t\tpath[i] = 1\n# \t\telif path[i] == b:\n# \t\t\tpath[i] = n\n# \t\telif path[i] == c:\n# \t\t\tpath[i] = 2\n# \t\telif path[i] == d:\n# \t\t\tpath[i] = 3\n# \t\telif path[i] == 1:\n# \t\t\tpath[i] = a\n# \t\telif path[i] == n:\n# \t\t\tpath[i] = b\n# \t\telif path[i] == 2:\n# \t\t\tpath[i] = c\n# \t\telif path[i] == 3:\n# \t\t\tpath[i] = d"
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
