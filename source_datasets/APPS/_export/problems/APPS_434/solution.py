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
        _SRC = "import sys\nimport math\n\nn = int(sys.stdin.readline())\nif n <= 2:\n  print(1)\n  return\n\na = [int(s) for s in sys.stdin.readline().split()]\n\nst = -1 # index of first positive number in current subset of a\ned = -1 # index last positive number in current subset of a \n        # differation is (a[ed] - a[st])/(ed - st)\nleading_zeros = 0 # -1 before a[st]\nseg_count = 1\n\nfor (i, v) in enumerate(a):\n  if v == -1:\n    if st == -1:\n      leading_zeros += 1\n    else:\n      if ed != -1:\n        # check if v should be a non-positive number\n        if a[ed] + (i-ed) * (a[ed] - a[st])/(ed-st) <= 0:\n          st = -1\n          ed = -1\n          leading_zeros = 1\n          seg_count += 1\n        else:\n          pass\n      else:\n        pass\n  else:\n    if st == -1:\n      st = i # find first positive number\n    else:\n      if ed == -1:\n        ed = i\n        #print(i)\n        if (v - a[st]) % (i-st) != 0 or a[st] - (v-a[st])/(i-st) * leading_zeros <= 0:\n          # a[st..i] can't be an arithmetic progression\n          st = i\n          ed = -1\n          seg_count += 1\n          leading_zeros = 0\n        else:\n          ed = i\n      else:\n        if (v-a[ed])%(i-ed) != 0 or (v-a[ed]) * (ed - st) != (a[ed] - a[st]) * (i-ed):\n          st = i\n          ed = -1\n          seg_count += 1\n          leading_zeros = 0\n        else:\n          ed = i #leave ed the first positive number after a[st] is also ok\n  #print( \"[\" +str(st) + \" \" + str(ed) + \"] \" + str(seg_count) + \" \" + str(leading_zeros) )\n\nprint(seg_count)"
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
