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
        _SRC = "class BIT():\n    def __init__(self,n):\n        self.BIT=[0]*(n+1)\n        self.num=n\n\n    def query(self,idx):\n        res_sum = 0\n        while idx > 0:\n            res_sum += self.BIT[idx]\n            idx -= idx&(-idx)\n        return res_sum\n\n    #Ai += x O(logN)\n    def update(self,idx,x):\n        while idx <= self.num:\n            self.BIT[idx] += x\n            idx += idx&(-idx)\n        return\n\nal = [chr(97+i) for i in range(26)]\n\nn = int(input())\ns = input()\ns = [s[i] for i in range(n)]\ngoal = s[::-1]\n\ndic = {a:[] for a in al}\n\nfor i in range(n):\n    dic[goal[i]].append(i)\n\nfor a in dic:\n    dic[a] = dic[a][::-1]\n\nseq = [-1 for i in range(n)]\nfor i in range(n):\n    seq[i] = dic[s[i]].pop() + 1\n\nres = 0\nbit = BIT(n)\nfor i in range(n):\n    res += i - bit.query(seq[i])\n    bit.update(seq[i],1)\n\nprint(res)\n"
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
