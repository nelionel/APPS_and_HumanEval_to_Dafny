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
        _SRC = "def takeClosest(myList, myNumber):\n\n    \"\"\"\n\n    Assumes myList is sorted. Returns closest value to myNumber.\n\n\n\n    If two numbers are equally close, return the smallest number.\n\n    \"\"\"\n\n    if len(myList) == 0:\n\n        return 9e10\n\n    pos = bisect_left(myList, myNumber)\n\n    if pos == 0:\n\n        return myList[0]\n\n    if pos == len(myList):\n\n        return myList[-1]\n\n    before = myList[pos - 1]\n\n    after = myList[pos]\n\n    if after - myNumber < myNumber - before:\n\n       return after\n\n    else:\n\n       return before\n\n\n\nfrom bisect import bisect_left\n\nfrom math import ceil\n\n\n\nn, m, n_stairs, n_elevators, v = map(int, input().split(\" \"))\n\n\n\nif n_stairs > 0:\n\n    stairs = list(map(int, input().split(\" \")))\n\nelse:\n\n    stairs = []\n\n    input()\n\nif n_elevators > 0:\n\n    elevators = list(map(int, input().split(\" \")))\n\nelse:\n\n    elevators = []\n\n    input()\n\nqueries = int(input())\n\nres = []\n\nfor i in range(queries):\n\n    x1, y1, x2, y2 = map(int, input().split(\" \"))\n\n    next_elevator = takeClosest(elevators, (y1 + y2) / 2)\n\n    next_stairs = takeClosest(stairs, (y1 + y2) / 2)\n\n    time_elevator = abs(x1 - x2) / v\n\n    time_stairs = abs(x1 - x2)\n\n\n\n    mi = min(y1, y2)\n\n    ma = max(y1, y2)\n\n    if next_elevator < mi:\n\n        time_elevator += (mi - next_elevator) * 2\n\n    elif next_elevator > ma:\n\n        time_elevator += (next_elevator - ma) * 2\n\n\n\n    if next_stairs < mi:\n\n        time_stairs += (mi - next_stairs) * 2\n\n    elif next_stairs > ma:\n\n        time_stairs += (next_stairs - ma) * 2\n\n\n\n    dis = abs(y1 - y2)\n\n    if time_elevator < time_stairs:\n\n        dis += time_elevator\n\n    else:\n\n        dis += time_stairs\n\n    if x1 == x2:\n\n        res.append(abs(y1 - y2))\n\n    else:\n\n        res.append(ceil(dis))\n\nprint(*res, sep=\"\\n\")\n\n\n\n# Made By Mostafa_Khaled"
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
