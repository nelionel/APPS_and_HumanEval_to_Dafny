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
        _SRC = "def main():\n    n,q=map(int,input().split())\n    ab=[list(map(int,input().split())) for _ in range(n-1)]\n    tree=[list() for _ in range(n)]\n    score=[0]*n\n    for a,b in ab:\n        a,b=a-1,b-1\n        tree[a].append(b)\n        tree[b].append(a)\n    e = [0]\n    while len(e) > 0:\n        i = e.pop()\n        for j in tree[i]:\n            tree[j].remove(i)\n            e.append(j)\n    px=[list(map(int,input().split())) for _ in range(q)]\n    for p,x in px:\n        p-=1\n        score[p]+=x\n    add(tree,score)\n    print(*score)\n\ndef add(tree,score):\n    s=tree[0][:]\n    for i in s:\n        score[i] += score[0]\n    while len(s)>0:\n        t = s.pop()\n        for i in tree[t]:\n            s.append(i)\n            score[i] += score[t]\n\ndef __starting_point():\n    main()\n__starting_point()"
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
