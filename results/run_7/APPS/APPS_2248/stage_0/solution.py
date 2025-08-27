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
        _SRC = "3\n\n__import__(\"sys\").setrecursionlimit(10 ** 6)\nimport threading\n\nthreading.stack_size(64 * 1024 * 1024)\n\ndef dfs(u, h, par, tr, arr):\n    arr[u] = h\n    for v in tr[u]:\n        if v != par:\n            dfs(v, h + 1, u, tr, arr)\n\ndef longpathv(tr, v):\n    n = len(tr)\n    arr = [0] * n\n    dfs(v, 0, -1, tr, arr)\n    ans = max(list(range(n)), key=lambda x: arr[x])\n    return ans, arr[ans]\n\ndef longpath(tr):\n    return longpathv(tr, longpathv(tr, 0)[0])[1]\n\ndef main(tr):\n    print(longpath(tr))\n\nn, m = list(map(int, input().split()))\ntr = [[] for i in range(n)]\nfor i in range(m):\n    a, b = list(map(int, input().split()))\n    a -= 1\n    b -= 1\n    tr[a].append(b)\n    tr[b].append(a)\n\nth = threading.Thread(target=main, args=tuple([tr]))\nth.start()\n"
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
