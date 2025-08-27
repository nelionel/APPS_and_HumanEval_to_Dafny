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
        _SRC = "def gen(o, gen1):\n    if o == len(my_arr):\n        fp = 1\n        sp = 1\n        \n        for i in range(len(my_arr)):\n            fp *= my_arr[i][0] ** gen1[i]\n            sp *= my_arr[i][0] ** (my_arr[i][1] - gen1[i])\n            \n        if (h * fp >= a and w * sp >= b) or (h * fp >= b and w * sp >= a):\n            return True\n        \n        return False\n    \n    for i in range(my_arr[o][1] + 1):\n        if gen(o + 1, gen1 + [i]):\n            return True\n        \n    return False\n\n\na, b, h, w, n = map(int, input().split())\n\narr = list(map(int, input().split()))\narr.sort(reverse = True)\n\narr2 = []\nfor i in range(n):\n    if (not i) or arr[i] != arr[i - 1]:\n        arr2.append([arr[i], 1])\n    else:\n        arr2[-1][1] += 1\n    \n    \nif (h >= a and w >= b) or (h >= b and w >= a):\n    print(0)\nelse:\n    my_arr = []\n    j = -1\n    ans = -1\n    for i in range(1, min(34, len(arr)) + 1):\n        if my_arr and my_arr[-1] < arr2[j]:\n            my_arr[-1][1] += 1\n        else:\n            j += 1\n            my_arr.append([arr2[j][0], 1])\n            \n        if gen(0, []):\n            ans = i\n            break\n        \n    print(ans)"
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
