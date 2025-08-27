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
        _SRC = "\n# returns answer to the subproblem with interval range [start, end],\n# but with a total of \"extra\" additional stuff on the end\n# that must be deleted last.\nmemo = {}\ndef f(dat, rewards, start, end, extra):\n    curr = (start, end, extra)\n    if curr in memo:\n        return memo[curr]\n    \n    if start > end:\n        return 0\n    if start == end:\n        memo[curr] = rewards[dat[start] + extra]\n        return memo[curr]\n    \n    # test all possible \"cut points\".\n    # \"cut\" is the earliest index to die in the same deletion as \"end\".\n    out = 0\n    for cut in range(end, start-1, -2):\n        if cut == end:\n            # in this case, we're deleting the last interval right away.\n            out_curr = rewards[dat[cut] + extra]\n            out_curr += f(dat, rewards, start, cut-1, 0)\n        else:\n            # split into 2 pieces:\n            # 1) slots [start, cut] plus [end + extra]\n            # 2) slots [cut+1, end-1] (with no extra, this needs to get deleted first).\n            out_curr = f(dat, rewards, start, cut, extra + dat[end])\n            out_curr += f(dat, rewards, cut+1, end-1, 0)\n        \n        out = max(out, out_curr)\n    \n    memo[curr] = out\n    return memo[curr]\n\ndef solve(dat_str, rewards_orig):\n    # break into intervals.\n    dat = []\n    pos = 0\n    while pos < len(dat_str):\n        end = pos\n        while end < len(dat_str) and dat_str[pos] == dat_str[end]:\n            end += 1\n\n        dat.append(end - pos)\n        pos = end\n    \n    # compute the highest-value way to remove a run of size k.\n    # (google translated from C++ thinking)\n    rewards = [0, rewards_orig[0]]\n    for k in range(2, len(rewards_orig) + 1):\n        # print(\n        #     \"{}: {}\".format(\n        #         k,\n        #         [\n        #             rewards[k-j] + rewards_orig[j-1]\n        #             for j in range(1, k+1)\n        #         ]\n        #     )\n        # )\n        rewards.append(\n            max(\n                rewards[k-j] + rewards_orig[j-1]\n                for j in range(1, k+1)\n            )\n        )\n    \n    # print(\"dat: {}\".format(dat))\n    # print(\"rewards: {}\".format(rewards))\n    \n    return f(dat, rewards, 0, len(dat)-1, 0)\n\n# get the integer\nint_dummy = input()\n# get the string\ndat_str = input().strip()\n# get the array\nrewards_input = input().strip().split()\nrewards_ints = [int(x) for x in rewards_input]\n\n# print(dat_str)\n# print(rewards_ints)\n\nprint((\n    solve(\n        dat_str,\n        rewards_ints,\n    )\n))\n\n\n# dat_test = \"10101\"\n# rewards_test = [3, 10, 15, 15, 15]\n# print(solve(dat_test, rewards_test))\n"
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
