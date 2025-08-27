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
        _SRC = "n, k = [int(x) for x in input().strip().split(\" \")]\np = 10**9 + 7\n\nnum_list = [int(x) for x in input().strip().split(\" \")]\nnum_list = sorted(num_list, reverse = True)\n\nans = 1\nl_idx = 0\nr_idx = -1\n\nif num_list[0] < 0 and k % 2 == 1:\n  for i in range(k):\n    ans = (ans * num_list[i]) % p\nelse:\n  while True:\n    if k >= 2:\n      l_prod = num_list[l_idx] * num_list[l_idx+1]\n      r_prod = num_list[r_idx] * num_list[r_idx-1]\n      if l_prod >= r_prod:\n        ans = (ans * num_list[l_idx]) % p\n        l_idx +=1\n        k -= 1\n      else:\n        ans = (ans * r_prod) % p\n        r_idx -=2\n        k -= 2\n    elif k == 1:\n      ans = (ans * num_list[l_idx]) % p\n      ans %= p\n      break\n    else:\n      break\n\nprint(ans)\n"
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
