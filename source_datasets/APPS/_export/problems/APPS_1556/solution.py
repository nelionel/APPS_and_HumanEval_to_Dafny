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
        _SRC = "import heapq as hq\nfrom math import ceil\nn, k, x = [int(i) for i in input().strip().split(' ')]\narr = [int(i) for i in input().strip().split(' ')]\nis_neg = False\nfor i in arr:\n    if i < 0:\n        is_neg = True if is_neg == False else False\n\nnarr = [[abs(i), pos, i < 0] for pos, i in enumerate(arr)]\nhq.heapify(narr)\nif is_neg:\n    while k > 0:\n        hq.heapreplace(narr, [narr[0][0]+x, narr[0][1], narr[0][2]])\n        k -= 1\nelse:\n    minode = hq.heappop(narr)\n    mi = minode[0]\n    kswitch = ceil(mi/x) #make the off number of negatives\n    if kswitch > k:\n        kswitch = k\n    else:\n        minode[2] = False if minode[2] == True else True\n    k -= kswitch\n\n    hq.heappush(narr, [abs(mi-kswitch*x), minode[1], minode[2]])\n    while k > 0:\n        hq.heapreplace(narr, [narr[0][0]+x, narr[0][1], narr[0][2]])\n        k -= 1\n\nnarr = sorted(narr, key=lambda x:x[1])\narr = [str(i[0]*(-1 if i[2] else 1)) for i in narr]\nprint(\" \".join(arr))"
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
