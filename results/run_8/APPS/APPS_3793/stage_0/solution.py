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
        _SRC = "import itertools\nfrom itertools import permutations as perm\n\nl = [[int(x) for x in input().split()] for i in range(8)]\n\ndef dist2(p0,p1):\n    return sum([(p0[i]-p1[i])**2 for i in range(3)])\n\ndef check(c):\n    dists = [[(c[i][0]-c[j][0])**2+(c[i][1]-c[j][1])**2+(c[i][2]-c[j][2])**2 for i in range(8)] for j in range(8)]\n    s2 = min([min(l) for l in dists])\n    return all([sorted(l) == [0,s2,s2,s2,2*s2,2*s2,2*s2,3*s2] for l in dists])\n\ndef sub(p0,p1):\n    return [p0[i]-p1[i] for i in range(3)]\n\ndef add(p0,p1):\n    return [p0[i]+p1[i] for i in range(3)]\n\ndef div(p0,x):\n    return [p0[i]//x for i in range(3)]\n\ndef cross(p0,p1):\n    return [p0[(i+1)%3]*p1[(i+2)%3]-p0[(i+2)%3]*p1[(i+1)%3] for i in range(3)]\n\ndef match(p0,p1):\n    return sorted(p0) == sorted(p1)\n\ndef poss(i,prior,s):\n    if i == len(l): return check(prior)\n    for p in perm(l[i]):\n        if i == 1: print(p)\n        possible = True\n        for p2 in prior:\n            if dist2(p,p2) not in [s,2*s,3*s]:\n                possible = False\n                break\n        if possible:\n            if poss(i+1,prior+[p]): return True\n    return False\n\nsolved = False\nfor l2 in perm(l,3):\n    p0 = l2[0]\n    for p1 in perm(l2[1]):\n        s2 = dist2(p0,p1)\n        if s2 == 0: continue\n        s = round(s2**.5)\n        if s**2 != s2: continue\n        for p2 in perm(l2[2]):\n            if dist2(p0,p2) != s2 or dist2(p1,p2) != 2*s2: continue\n            p3 = sub(add(p1,p2),p0)\n            x = div(cross(sub(p1,p0),sub(p2,p0)),s)\n            p4,p5,p6,p7 = add(p0,x),add(p1,x),add(p2,x),add(p3,x)\n            l3 = [p0,p1,p2,p3,p4,p5,p6,p7]\n            if sorted([sorted(p) for p in l]) == sorted([sorted(p) for p in l3]):\n                print(\"YES\")\n                used = [False for i in range(8)]\n                for p in l:\n                    for i in range(8):\n                        if used[i]: continue\n                        if match(p,l3[i]):\n                            print(l3[i][0],l3[i][1],l3[i][2])\n                            used[i] = True\n                            break\n                solved = True\n                break\n        if solved: break\n    if solved: break\n\nif not solved: print(\"NO\")\n#if not poss(1,[l[0]]): print(\"NO\")\n"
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
