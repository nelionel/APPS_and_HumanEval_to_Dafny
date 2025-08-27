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
        _SRC = "import heapq\nimport sys\nfrom collections import defaultdict, Counter\nfrom functools import reduce\n\n\nn, m = list(map(int, input().split()))\narr = []\nfor _ in range(n):\n    arr.append(list(map(int, input().split())))\n\nrows = []\nfor i in range(n):\n    row = set()\n    for j in range(m):\n        row.add(arr[i][j])\n    rows.append({x: i for i, x in enumerate(sorted(row))})\n\ncolumns = []\n\nfor j in range(m):\n    column = set()\n    for i in range(n):\n        column.add(arr[i][j])\n    columns.append({x: i for i, x in enumerate(sorted(column))})\n\n\ndef get_answer(i, j):\n    el = arr[i][j]\n    index1 = rows[i][el]\n    index2 = columns[j][el]\n    return max(index1, index2) + max(len(rows[i]) - index1,  len(columns[j]) - index2)\n\n\nfor i in range(n):\n    answer = []\n    for j in range(m):\n        answer.append(str(get_answer(i, j)))\n    print(' '.join(answer))\n"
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
