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
        _SRC = "from collections import defaultdict\n\n\nclass RobotRapping():\n    def __init__(self, n, m, battles):\n        self.n, self.m = n, m\n        self.battles = battles\n\n    def generate_graph(self, k):\n        edge_map = defaultdict(list)\n        rev_map = defaultdict(list)\n        for i in range(k):\n            edge_map[self.battles[i][0]-1].append((self.battles[i][1]-1, i))\n            rev_map[self.battles[i][1]-1].append((self.battles[i][0]-1, i))\n        return edge_map, rev_map\n\n    def check_order(self, num_battles):\n        edge_map, rev_map = self.generate_graph(num_battles)\n        outgoing_cnt = defaultdict(int)\n        for k in edge_map:\n            outgoing_cnt[k] = len(edge_map[k])\n        s = []\n        cntr = 0\n        for i in range(self.n):\n            if outgoing_cnt[i] == 0:\n                s.append(i)\n        while len(s) > cntr:\n            if len(s) > cntr+1 :\n                return False\n            else:\n                node = s[cntr]\n                for v in rev_map[node]:\n                    outgoing_cnt[v] -= 1\n                    if outgoing_cnt[v] == 0:\n                        s.append(v)\n                cntr += 1\n        return True\n\n    def min_battles(self):\n        if not self.check_order(self.m):\n            print(-1)\n        else:\n            mn, mx = 0, self.m\n            while mn < mx-1:\n                md = int((mn+mx)/2)\n                if self.check_order(md):\n                    mx = md\n                else:\n                    mn = md\n            print(mx)\n\n\n    def min_battles2(self):\n        edge_map, rev_map = self.generate_graph(self.m)\n        outgoing_cnt = defaultdict(int)\n        for k in edge_map:\n            outgoing_cnt[k] = len(edge_map[k])\n        s = []\n        cntr = 0\n        order = []\n        for i in range(self.n):\n            if outgoing_cnt[i] == 0:\n                s.append(i)\n        while len(s) > cntr:\n            if len(s) > cntr+1 :\n                print(-1)\n                return\n            else:\n                node = s[cntr]\n                order.append(node)\n                for v,_ in rev_map[node]:\n                    outgoing_cnt[v] -= 1\n                    if outgoing_cnt[v] == 0:\n                        s.append(v)\n                cntr += 1\n        mn_pos = -1\n        for i in range(1,self.n):\n            for v,ind in edge_map[order[i]]:\n                if v == order[i-1]:\n                    mn_pos = max(mn_pos, ind)\n                    break\n        print(mn_pos+1)\n\nn,m = list(map(int,input().strip(' ').split(' ')))\nbattles = []\nfor i in range(m):\n    x,y = list(map(int,input().strip(' ').split(' ')))\n    battles.append((x,y))\nrr = RobotRapping(n,m,battles)\nrr.min_battles2()\n"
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
