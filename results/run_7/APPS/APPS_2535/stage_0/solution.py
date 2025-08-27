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
        _SRC = "from re import findall\ndef f(num):\n if num == 0:\n  return 1\n else:\n  return num*f(num-1)\ndic = {1: [0,1,2,3,53,52],2: [4,5,6,7,50,51],3: [8,9,10,11,48,49],\n  4: [12,13,14,15,47,46], 5: [16,17,18,19,44,45],6:[20,21,22,23,42,43],\n  7:[24,25,26,27,40,41],8:[28,29,30,31,38,39],9:[32,33,34,35,36,37]}\ndef test():\n nonlocal inp,x\n net = 0\n for com in list(dic.values()):\n  count = 0\n  for xx in com:\n   if inp[xx] == '0':\n    count += 1\n  if count >= x:\n   net += f(count)/f(x)/f(count-x)\n return net\n    \n    \nx,n = [int(x) for x in findall(\"\\d+\",input())]\ncount,arr = 0,[]\nfor i in range(n):\n inp = input()\n count += test()\nprint(count)"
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
