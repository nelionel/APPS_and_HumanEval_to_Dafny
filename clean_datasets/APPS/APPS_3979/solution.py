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
        _SRC = "from collections import defaultdict, deque\n\ndef main():\n    n,m = map(int, input().split())\n    cap = [None]*(m+1)\n    same_cap = defaultdict(list)\n    q = deque()\n\n    def apply_cap(a, c):\n        if cap[a] is not None:\n            return cap[a] == c\n        q.append((a,c))\n        while q:\n            b = q.pop()\n            if b[1] == c:\n                if cap[b[0]] is None:\n                    cap[b[0]] = c\n                    q.extend(same_cap[b[0]])\n                    same_cap[b[0]] = []\n                elif cap[b[0]]!=c:\n                    return False\n\n        return True\n\n    def same(a,b):\n        same_cap[b].append((a,True))\n        same_cap[a].append((b,False))\n\n        if cap[a] == False:\n            return apply_cap(b, False)\n\n        if cap[b] == True:\n            return apply_cap(a, True)\n\n        return True\n\n    def process(p,c):\n        lp = p[0]\n        lc = c[0]\n        for i in range(1, min(lp,lc)+1):\n            if p[i]>c[i]:\n                return apply_cap(p[i], True) and apply_cap(c[i], False)\n            if p[i]<c[i]:\n                return same(p[i], c[i])\n        return lp<=lc\n\n    p = list(map(int, input().split()))\n    for i in range(n-1):\n        c = list(map(int, input().split()))\n        if not process(p, c):\n            print ('No')\n            break\n        p = c\n    else:\n        print ('Yes')\n        res = []\n        for i,b in enumerate(cap):\n            if b:\n                res.append(i)\n        print(len(res))\n        print(' '.join(map(str,res)))\n\nmain()"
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
