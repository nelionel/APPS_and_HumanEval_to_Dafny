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
        _SRC = "def main():\n    n, m = list(map(int, input().split()))\n\n    cost1 = []\n    cost2 = []\n    cost3 = []\n\n    for i in range(n):\n        w, c = list(map(int, input().split()))\n        if w == 1:\n            cost1.append(c)\n        elif w == 2:\n            cost2.append(c)\n        else:\n            cost3.append(c)\n\n    cost1 = sorted(cost1)[::-1]\n    cost2 = sorted(cost2)[::-1]\n    cost3 = sorted(cost3)[::-1]\n    cost3_prefix = [0]\n    for c in cost3:\n        cost3_prefix.append(cost3_prefix[-1] + c)\n\n\n    dp = [(0, 0, 0)] * (m + 1)\n    dp[0] = (0, 0, 0)\n\n    for i in range(0, m):\n        cost, n1, n2 = dp[i]\n\n        if i + 1 <= m and n1 < len(cost1):\n            new_cost = cost + cost1[n1]\n            if dp[i + 1][0] < new_cost:\n                dp[i + 1] = (new_cost, n1 + 1, n2)\n        \n        if i + 2 <= m and n2 < len(cost2):\n            new_cost = cost + cost2[n2]\n            if dp[i + 2][0] < new_cost:\n                dp[i + 2] = (new_cost, n1, n2 + 1)\n\n        if n1 == len(cost1) and n2 == len(cost2):\n            break\n\n\n    dp_prefix = [0]\n    for x in dp[1:]:\n        dp_prefix.append(max(dp_prefix[-1], x[0]))\n\n    ans = 0\n    for k in range(len(cost3) + 1):\n        l = m - 3 * k\n        if l < 0:\n            continue\n\n        new_ans = cost3_prefix[k] + dp_prefix[l]\n        ans = max(new_ans, ans)\n\n    print(ans)\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
