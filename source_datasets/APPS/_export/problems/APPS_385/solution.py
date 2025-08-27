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
        _SRC = "n, m, p = [int(x) for x in input().split()]\nA = input().rstrip()\nB = input().rstrip()\n\npair = [0] * n\nstack = []\nfor (i, c) in enumerate(A):\n    if c == '(':\n        stack.append(i)\n    else:\n        j = stack.pop()\n        pair[i] = j\n        pair[j] = i\n\nstart = 0\npointer = p - 1\nleft = list(range(-1, n-1))\nright = list(range(1, n+1))\nleft[0] = None\nright[-1] = None\n\nfor c in B:\n    if c == 'R':\n        pointer = right[pointer]\n    elif c == 'L':\n        pointer = left[pointer]\n    else:\n        if pair[pointer] < pointer:\n            if right[pointer] is not None:\n                left[right[pointer]] = left[pair[pointer]]\n            if left[pair[pointer]] is not None:\n                right[left[pair[pointer]]] = right[pointer]\n            else:\n                start = right[pointer]\n\n            if right[pointer] is None:\n                pointer = left[pair[pointer]]\n            else:\n                pointer = right[pointer]\n        else:\n            if right[pair[pointer]] is not None:\n                left[right[pair[pointer]]] = left[pointer]\n            if left[pointer] is not None:\n                right[left[pointer]] = right[pair[pointer]]\n            else:\n                start = right[pair[pointer]]\n\n\n            if right[pair[pointer]] is None:\n                pointer = left[pointer]\n            else:\n                pointer = right[pair[pointer]]\n\ni = start\nwhile right[i] is not None:\n    print(A[i], end = '')\n    i = right[i]\nprint(A[i])\n"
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
