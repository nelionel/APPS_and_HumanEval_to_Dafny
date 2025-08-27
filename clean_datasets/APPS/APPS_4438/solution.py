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
        _SRC = "\n\ndef solve():\n    Point=[]\n    n=int(input())\n    for i in range(n):\n        x,y=list(map(int,input().split()))\n        Point.append((x,y))\n    data={}\n    for each in Point:\n        if each[0]<each[1]:\n            try:\n                tm=data[each[1]]\n            except KeyError:\n                data[each[1]]={}\n            try:\n                data[each[1]]['xi']=min(data[each[1]]['xi'],each[0])\n            except KeyError:\n                data[each[1]]['xi']=each[0]\n            try:\n                data[each[1]]['xa'] = max(data[each[1]]['xa'], each[0])\n            except KeyError:\n                data[each[1]]['xa'] = each[0]\n        else:\n            try:\n                tm=data[each[0]]\n            except KeyError:\n                data[each[0]]={}\n            try:\n                data[each[0]]['yi']=min(data[each[0]]['yi'],each[1])\n            except KeyError:\n                data[each[0]]['yi']=each[1]\n            try:\n                data[each[0]]['ya']=max(data[each[0]]['ya'],each[1])\n            except KeyError:\n                data[each[0]]['ya'] = each[1]\n    pre1=(0,0,0)\n    pre2=(0,0,0)\n    for each in sorted(data.keys()):\n        x1,y1,w1=pre1\n        x2,y2,w2=pre2\n        if len(data[each])==2:\n            if 'xa' in data[each]:\n                x3, y3 = data[each]['xa'], each\n                x4, y4 = data[each]['xi'], each\n            if 'ya' in data[each]:\n                x3, y3 = each, data[each]['ya']\n                x4, y4 = each, data[each]['yi']\n        else:\n            x3,y3=data[each]['xi'],each\n            x4,y4=each,data[each]['yi']\n        d=abs(x3-x4)+abs(y3-y4)\n        pre1 = (x3, y3, min(abs(x1 - x4) + abs(y1 - y4) + w1 + d, abs(x2 - x4) + abs(y2 - y4) + w2 + d))\n        pre2=(x4,y4,min(abs(x1-x3)+abs(y1-y3)+w1+d,abs(x2-x3)+abs(y2-y3)+w2+d))\n    print(min(pre1[2],pre2[2]))\n\ndef __starting_point():\n    solve()\n\n__starting_point()"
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
