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
        _SRC = "from sys import stdin\nfrom collections import defaultdict\n\ndef main():\n  stdin.readline()\n  num = {}\n  stat = lambda word: (word.count('r'), \n      len(word), num.setdefault(word, len(num)))\n  essay = list(map(stat, stdin.readline().lower().split()))\n  queue = []\n  for word in essay:\n    queue.append(word)\n  n_synonym = int(stdin.readline())\n  synonym = defaultdict(list)\n  for i in range(n_synonym):\n    word, rep = map(stat, stdin.readline().lower().split())\n    synonym[rep[2]].append(word[2])\n    queue.append(rep)\n  queue.sort(reverse=True)\n  best = {}\n  while queue:\n    n_r, length, word = queue.pop()\n    if word in best:\n      continue\n    best[word] = n_r, length\n    for rep in synonym[word]:\n      if rep not in best:\n        queue.append((n_r, length, rep))\n\n  sum_n_r, sum_len = 0, 0\n  for n_r, length, word in essay:\n    n_r, length = best[word]\n    sum_n_r += n_r\n    sum_len += length\n  print(sum_n_r, sum_len)\n\ndef __starting_point():\n  main()\n__starting_point()"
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
