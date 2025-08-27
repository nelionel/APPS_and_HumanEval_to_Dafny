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
        _SRC = "'''input\n5 20\n45 -6\n34 -15\n10 34\n1 27\n40 -45\n\n\n'''\nimport sys\nfrom collections import defaultdict as dd\n\nmod=10**9+7\n\ndef ri(flag=0):\n\tif flag==0:\n\t\treturn [int(i) for i in sys.stdin.readline().split()]\n\telse:\n\t\treturn int(sys.stdin.readline())\n\n\nn, r = ri()\n\neventspos = []\neventsneg = []\nfor i in range(n):\n\ttemp =ri()\n\tif temp[1]>=0:\n\t\teventspos.append(temp)\n\telse:\n\t\teventsneg.append(temp)\n\neventspos.sort()\neventsneg.sort(key = lambda x: x[0]+x[1])\neventsneg.reverse()\n\nstatus =1\n\nans=0 \n\nfor i in range(len(eventspos)):\n\tif eventspos[i][0] <= r:\n\t\tr+= eventspos[i][1]\n\t\tans+=1\n\telse:\n\t\tstatus = 0\n\n\ncheck = [0 for i in range(r+1)]\n\n#print(eventsneg)\n\nfor i in range(len(eventsneg)):\n\tfor j in range(eventsneg[i][0] , r+1):\n\t\tif j+eventsneg[i][1]>=0:\n\t\t\tcheck[j+eventsneg[i][1]] = max(check[j+eventsneg[i][1]] , check[j]+1) \n\n\n\n# if status and r>=0 and sum(check)==len(check):\n# \tprint(\"YES\")\n# else:\n# \tprint(\"NO\")\n\n#print(eventsneg,eventspos)\n\nprint(max(check) + ans\t)\n"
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
