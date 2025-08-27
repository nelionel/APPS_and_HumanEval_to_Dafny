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
        _SRC = "# 10\n# + 8\n# + 9\n# + 11\n# + 6\n# + 1\n# ? 3\n# - 8\n# ? 3\n# ? 8\n# ? 11\n\nMAX_BIT = 30\n\nclass Node:\n    def __init__(self):\n        self.left = None\n        self.right = None\n        self.leftCnt = 0\n        self.rightCnt = 0\n    \n    def AddRight(self):\n        if self.right == None:\n            self.right = Node()\n            self.rightCnt = 1\n        else:\n            self.rightCnt += 1\n    \n    def AddLeft(self):\n        if self.left == None:\n            self.left = Node()\n            self.leftCnt = 1\n        else:\n            self.leftCnt += 1\n\n    def RemRight(self):\n        self.rightCnt -= 1\n    \n    def RemLeft(self):\n        self.leftCnt -= 1\n\n    def Left(self):\n        return self.left != None and self.leftCnt > 0\n\n    def Right(self):\n        return self.right != None and self.rightCnt > 0\n\ndef insert(u, num, dig=MAX_BIT):\n    if dig < 0:\n        return\n    \n    bit = (num>>dig)&1\n    if bit > 0: #insert to right\n        u.AddRight()\n        insert(u.right, num, dig-1)\n    else:\n        u.AddLeft()\n        insert(u.left, num, dig-1)\n\ndef remove(u, num, dig=MAX_BIT):\n    if dig < 0:\n        return\n    \n    bit = (num>>dig)&1\n    if bit > 0: #remove right\n        u.RemRight()\n        remove(u.right, num, dig-1)\n    else:\n        u.RemLeft()\n        remove(u.left, num, dig-1)\n\ndef cal(u, num, dig=MAX_BIT):\n    if dig < 0 or u == None:\n        return 0\n    \n    bit = (num>>dig)&1\n    if bit > 0: #try to go to left first\n        if u.Left(): #if valid\n            return (1<<dig) + cal(u.left, num, dig-1)\n        elif u.Right():\n            return cal(u.right, num, dig-1)\n    else: #try to go to right first\n        if u.Right():\n            return (1<<dig) + cal(u.right, num, dig-1)\n        elif u.Left():\n            return cal(u.left, num, dig-1)\n    return 0\n\ndef main():\n    root = Node()\n    insert(root, 0)\n\n    n = int(input())\n    for i in range(n):\n        tmp = input().split()\n        num = int(tmp[1])\n        if tmp[0] == \"+\":\n            insert(root, num)\n        elif tmp[0] == \"-\":\n            remove(root, num)\n        else:\n            print(cal(root, num))\n\nmain()"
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
