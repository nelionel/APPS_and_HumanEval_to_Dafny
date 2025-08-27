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
        _SRC = "# -*- coding: utf-8 -*-\n\"\"\"\nCreated on Mon Jan  8 10:20:50 2018\n\n@author: yanni\n\"\"\"\n\n#import random\n\nn, T = [int(x) for x in input().split()]\n#n, T = [100000,10000*10000]\nprob = []\nvals = [set() for stuff in range(n+2)]\nfor i in range(n):\n    a, t = [int(x) for x in input().split()]\n    #a = random.randint(1,n)\n    #t = random.randint(1, 10000)\n    prob.append((i+1,a,t))\nprob.sort(key = lambda tup: tup[2])\ncurrindex = 0\nmaxindex = -1\nsolve = set()\nmem = set()\ntimeleft = T\ntarget = 1\n\nfor currindex in range(n):\n    i, a, t = prob[currindex]\n    if (timeleft < t):\n        break\n    if (timeleft >= t and a >= target):\n        vals[a].add(currindex)\n        solve.add(currindex)\n        timeleft -= t\n        if (len(solve) == target):\n            maxindex = currindex\n            #print(target)\n            for p in vals[target]:\n                solve.remove(p)\n                timeleft += prob[p][2]\n            target += 1\n\nbestsolve = solve | vals[target-1]\nsolvelist = [x for x in bestsolve if x<=maxindex]\ntarget = len(solvelist)\nprint(target)\nprint(target)\nfor p in solvelist:\n    print(prob[p][0], end=\" \")\nprint()"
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
