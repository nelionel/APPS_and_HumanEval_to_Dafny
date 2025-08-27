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
        _SRC = "import sys\nfrom heapq import heappush, heappop\n\nn = int(input())\na = list(map(int, input().split()))\n\ncount = {}\n\nfor x in a:\n\tif x in count:\n\t\tcount[x] = count[x] + 1\n\telse:\n\t\tcount[x] = 1\n\ncount = sorted(list(count.items()))\n#print(count)\n\ncost= list(map(int, input().split()))\nmax_cost = max(cost)\n\na = list(zip(a, cost))\na = sorted(a)\npriority = list([max_cost - x for x in [x[1] for x in a]])\na = list(zip(priority, a))\n\ni = 0\nqueue = []\nqueue_cost = 0\nresult = 0\n\n#print(a)\n\nfor j in range(len(count)):\n\tx, c = count[j]\n\t#print('x = ', x)\n\twhile i < len(a) and a[i][1][0] == x:\n\t\tqueue_cost += a[i][1][1]\n\t\theappush(queue, a[i])\n\t\ti += 1\n\n\t#print('queue = ', queue)\n\ty = x\n\twhile len(queue) > 0 and (j == len(count) - 1 or count[j + 1][0] != y):\n\t\tpopped = heappop(queue)\n\t\t#print(popped, queue)\n\t\tqueue_cost -= popped[1][1]\n\t\t#print(queue_cost)\n\t\tresult += queue_cost\n\t\ty += 1\n\n# while len(queue) > 0:\n# \tpopped = heappop(queue)\n# \tqueue_cost -= popped[1][1]\n# \tresult += queue_cost\n\nprint(result)\n"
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
