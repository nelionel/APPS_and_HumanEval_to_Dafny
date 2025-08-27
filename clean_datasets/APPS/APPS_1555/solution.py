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
        _SRC = "'''input\n3 3\n>>>\n<<<\n>>>\n'''\n#print(input().split())\nn, m = list(map(int, input().split()))\n#return\ng = []\nfor i in range(n):\n\tg += [input()]\n# print(g)\n\n\nmemo = {}\n\ndef dfs(u):\n\tif u not in memo:\n\t\tmemo[u] = res = 1\n\t\tif u < n:\n\t\t\tfor v in range(m):\n\t\t\t\tif g[u][v] == '>':\n\t\t\t\t\tres = max(res, dfs(n + v) + 1)\n\t\t\tfor v in range(m):\n\t\t\t\tif g[u][v] == '=':\n\t\t\t\t\tres = max(res, dfs(n + v))\n\t\t\tfor v in range(m):\n\t\t\t\tif g[u][v] == '=':\n\t\t\t\t\tmemo[n + v] = max(memo[n + v], res)\n\t\telse:\n\t\t\tfor v in range(n):\n\t\t\t\tif g[v][u - n] == '<':\n\t\t\t\t\tres = max(res, dfs(v) + 1)\n\t\t\tfor v in range(n):\n\t\t\t\tif g[v][u - n] == '=':\n\t\t\t\t\tres = max(res, dfs(v))\n\t\t\tfor v in range(n):\n\t\t\t\tif g[v][u - n] == '=':\n\t\t\t\t\tmemo[v] = max(memo[v], res)\n\t\tmemo[u] = res\n\treturn memo[u]\nans = [0] * (n + m)\nfor i in range(n + m):\n\tans[i] = dfs(i)\nfor i in range(n):\n\tfor j in range(m):\n\t\tif g[i][j] == '=' and ans[i] != ans[n + j]:\n\t\t\tprint(\"No\")\n\t\t\treturn\n\t\tif g[i][j] == '<' and ans[i] >= ans[n + j]:\n\t\t\tprint(\"No\")\n\t\t\treturn\n\t\tif g[i][j] == '>' and ans[i] <= ans[n + j]:\n\t\t\tprint(\"No\")\n\t\t\treturn\nprint(\"Yes\")\nprint(*ans[:n])\nprint(*ans[n:])\n"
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
