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
        _SRC = "import math\nimport re\nfrom fractions import Fraction\nfrom collections import Counter\n\nclass Task:\n    ips = []\n    k = 0\n    answer = ''\n    \n    def __init__(self):\n        n, self.k = [int(x) for x in input().split()]\n        self.ips = ['' for _ in range(n)]\n        for i in range(len(self.ips)):\n            self.ips[i] = input()\n\n    def solve(self):\n        ips, k = self.ips, self.k\n        ipAsNumbers = []\n        for currentIp in ips:\n            number = 0\n            parts = currentIp.split('.')\n            for i in range(0, len(parts)):\n                number += int(parts[i]) * 2**(32 - (i + 1) * 8)\n            ipAsNumbers += [number]\n\n        mask = 0\n        for i in range(31, -1, -1):\n            mask += 2**i\n            netAddresses = set()\n            for ip in ipAsNumbers:\n                netAddresses.add(mask & ip)\n            if len(netAddresses) == k:\n                mask = bin(mask)[2:]\n                self.answer = '.'.join([str(int(mask[i : i + 8], 2)) \\\n                    for i in range(0, len(mask), 8)])\n                return\n        self.answer = '-1'\n\n\n    def printAnswer(self):\n        print(self.answer)\n        #for line in self.answer:\n        #    print(line)\n\ntask = Task()\ntask.solve()\ntask.printAnswer()\n"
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
