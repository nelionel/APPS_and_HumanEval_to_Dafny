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
        _SRC = "def main():\n  n = int(input())\n\n  if n % 2 != 0:\n    print(-1)\n    return\n\n  links = [[1, set()] for i in range(1, n+1)]\n  W = 0\n  L = 1\n\n  i = 0\n  while i < n-1:\n    i += 1\n    [a, b] = [int(x) for x in input().split()]\n    links[a-1][L].add(b-1)\n    links[b-1][L].add(a-1)\n\n  count = 0\n  sear = 0\n  cur = 0\n  while sear < n:\n    li = cur\n    l = links[li]\n    if len(l[L]) != 1:\n      if sear == cur:\n        sear += 1\n      cur = sear\n      continue\n    \n    mi = l[L].pop()\n    m = links[mi]\n    if l[W] % 2 == 0:\n      count += 1\n    else:\n      m[W] += 1\n\n    m[L].remove(li)\n    if mi < sear:\n      cur = mi\n    else:\n      sear += 1\n      cur = sear\n\n  print(count)\n\nmain()\n"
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
