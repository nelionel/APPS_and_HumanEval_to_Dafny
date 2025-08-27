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
        _SRC = "n,m = list(map(int,input().split()))\nae = [[] for _ in range(n)]\nfor _ in range(m):\n    a,b = list(map(int,input().split()))\n    ae[a-1].append(b-1)\n    ae[b-1].append(a-1)\nmn = -1\nnbr = n\nfor i in range(n):\n    if len(ae[i])<nbr:\n        mn = i\n        nbr = len(ae[i])\nkeep = ae[mn]\nok = n-len(keep)\nwhile True:\n    toDel = -1\n    for i in keep:\n        aeo = len(ae[i])\n        for j in ae[i]:\n            if j in keep:\n                aeo -= 1\n                if aeo<ok: break\n        if aeo<ok:\n            toDel = i\n            break\n    if toDel == -1:\n        break\n    else:\n        keep.remove(i)\n        ok += 1\nout = [ok]\nd = {}\n\nif len(keep) == 1: out.append(1)\nelif len(keep) == 0: out = out\nelse:\n    keep.sort()\n    for i in range(len(keep)):\n        d[keep[i]] = i\n\n    edg = [[] for _ in range(len(keep))]\n    for i in range(len(keep)):\n        for j in range(len(keep)):\n            if i == j: continue\n            edg[i].append(j)\n            edg[j].append(i)\n\n    for i in keep:\n        for j in ae[i]: \n            if j in keep:\n                if d[j] in edg[d[i]]: edg[d[i]].remove(d[j])\n                if d[i] in edg[d[j]]: edg[d[j]].remove(d[i])\n    used = [False]*len(keep)\n    uss = 0\n    while uss<len(keep):\n        fi = -1\n        for i in range(len(keep)):\n            if not used[i]:\n                fi = i\n                break\n        bfs = [fi]\n        used[fi] = True\n        usn = 1\n        uss += 1\n        while len(bfs) > 0:\n            temp = bfs.pop()\n            for i in edg[temp]:\n                if not used[i]:\n                    used[i] = True\n                    bfs.append(i)\n                    uss += 1\n                    usn += 1\n        out.append(usn)\n\nout.sort()\nprint(len(out))\nprint(' '.join(map(str,out)))\n"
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
