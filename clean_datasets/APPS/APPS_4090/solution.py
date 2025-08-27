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
        _SRC = "n = int(input())\narr = input()\nfinal = len(arr)\narr = arr.split()\nlens = [0 for x in range(n)]\nvisit = [0 for x in range(n)]\ncnt = 0\nans = 0\nfor i in range(n):\n  if visit[i]:\n    continue\n  lens[cnt] = len(arr[i])\n  for j in range(i+1,n):\n    if arr[j]==arr[i]:\n      arr[j] = cnt\n      visit[j] = 1\n  arr[i] = cnt\n  cnt += 1\nfor i in range(n):\n  for j in range(i,n):\n    temp = arr[i:j+1]\n    ind = 1\n    found = 0\n    len2 = j-i+1\n    cur = 0\n    kmp = [0 for x in range(len2)]\n    while ind < len2:\n      if temp[ind] == temp[cur]:\n        cur += 1\n        kmp[ind] = cur\n        ind += 1\n      else:\n        if cur != 0:\n          cur -= 1\n        else:\n          kmp[ind] = 0\n          ind += 1\n    ind = 0\n    cur = 0\n    while ind < n:\n      if arr[ind] == temp[cur]:\n        ind += 1\n        cur += 1\n      if cur == len2:\n        found += 1\n        cur = 0\n      elif ind < n and temp[cur] != arr[ind]:\n        if cur != 0:\n          cur = kmp[cur-1]\n        else:\n          ind += 1\n    if found>1:\n      res = 0\n      for k in temp:\n        res += (lens[k]-1)*(found)\n      res += (len(temp)-1)*(found)\n      ans = max(ans,res)\nprint(final-ans)"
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
