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
        _SRC = "import sys\nsys.setrecursionlimit(100000)\nINF = 1e9\n \n \nclass Point:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y\n \n \ndef distance(p1, p2):\n    x = p1.x - p2.x\n    y = p1.y - p2.y\n    return (x ** 2 + y ** 2) ** 0.5\n \n \ndef brute_force(point_set, left, right):\n    min_dist = INF\n    for i in range(left, right):\n        for j in range(i + 1, right):\n            min_dist = min(min_dist, distance(point_set[i], point_set[j]))\n    return min_dist\n \n \ndef strip_closest(point_set, left, right, mid, dist_min):\n    point_mid = point_set[mid]\n    splitted_points = []\n    for i in range(left, right):\n        if abs(point_set[i].x - point_mid.x) <= dist_min:\n            splitted_points.append(point_set[i])\n    splitted_points.sort(key=lambda p: p.y)\n \n    smallest = INF\n    l = len(splitted_points)\n    for i in range(0, l):\n        for j in range(i + 1, l):\n            if not (splitted_points[j].y - splitted_points[i].y) < dist_min:\n                break\n            d = distance(splitted_points[i], splitted_points[j])\n            smallest = min(smallest, d)\n    return smallest\n \n \ndef closest_util(point_set, left, right):\n    if right - left <= 3:\n        return brute_force(point_set, left, right)\n    mid = (right + left) // 2\n    dist_left = closest_util(point_set, left, mid)\n    dist_right = closest_util(point_set, mid + 1, right)\n    dist_min = min(dist_left, dist_right)\n    return min(dist_min, strip_closest(point_set, left, right, mid, dist_min))\n \n \nn = int(input())\na = list(map(int, input().split()))\npoint_set = []\nfor i in range(n):\n    if (i > 0):a[i] += a[i - 1]\n    point_set.append(Point(i , a[i]))\n\npoint_set.sort(key=lambda a: a.x)\nans = closest_util(point_set, 0, n)\nprint('%.0f' % (ans * ans))\n"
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
