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
        _SRC = "import sys\ninput = sys.stdin.readline\nsys.setrecursionlimit(100000)\n\ndef getN():\n    return int(input())\ndef getList():\n    return list(map(int, input().split()))\nimport math\nfrom bisect import bisect_left\n\n\nn, k = getList()\nnums = getList()\nnums.sort()\nhalf = (n // 2) + 1\nnums = nums[half-1:]\nsm = sum(nums)\n\ndef check(arr, k, tgt):\n    for num in arr:\n        sub = max(0, (tgt - num))\n        if sub == 0:\n            return True\n        k -= sub\n        if k < 0:\n            return False\n\n    return True\n\n\nmn = 0\nmx = 3 * (10 ** 9)\n# print(nums, sm)\nwhile(mx-mn > 1):\n    md = (mx+mn) // 2\n    # print(md)\n    if check(nums, k, md):\n        mn = md\n    else:\n        mx = md\n\nif not check(nums, k, md):\n    md -= 1\nprint(md)\n"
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
