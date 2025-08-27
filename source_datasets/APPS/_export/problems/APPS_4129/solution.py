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
        _SRC = "\nfrom queue import Queue\nfrom random import shuffle\nimport sys\nimport math\nimport os.path\n\n\nsys.setrecursionlimit(100000)\n\n# LOG\n\ndef log(*args, **kwargs):\n    print(*args, file=sys.stderr, **kwargs)\n\n\n# INPUT\n\ndef ni():\n    return map(int, input().split())\n\n\ndef nio(offset):\n    return map(lambda x: int(x) + offset, input().split())\n\n\ndef nia():\n    return list(map(int, input().split()))\n\n\n# CONVERT\ndef toString(aList, sep=\" \"):\n    return sep.join(str(x) for x in aList)\n\n\ndef toMapInvertIndex(aList):\n    return {k: v for v, k in enumerate(aList)}\n\n\n# SORT\ndef sortId(arr):\n    return sorted(range(len(arr)), key=lambda k: arr[k])\n\n\n# MAIN\n\nn,m,s = ni()\n\ns -= 1\n\nadj = [[] for _ in range(n)]\n\nfor i in range(m):\n    u,v = nio(-1)\n    if (v != s):\n        adj[u].append(v)\n\nstack = []\n\nvisited= [False]*n\n\ndef dfs(x):\n    nonlocal visited\n    nonlocal stack\n    visited[x] = True\n    for y in adj[x]:\n        if not visited[y]:\n            dfs(y)\n\n    stack.append(x)\n\n\nfor i in range(n):\n    if not visited[i]:\n        dfs(i)\n\n# log(adj)\n# log(visited)\n# log(stack)\n\ncount = -1\n\ndef loang(x):\n    nonlocal visited\n    visited[x] = False\n    for y in adj[x]:\n        if visited[y]:\n            loang(y)\n\n\nfor x in stack[::-1]:\n    if visited[x]:\n        count += 1\n        loang(x)\n\nprint(count)"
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
