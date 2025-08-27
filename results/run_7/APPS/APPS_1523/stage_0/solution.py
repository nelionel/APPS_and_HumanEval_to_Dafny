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
        _SRC = "n, k = list(map(int, input().strip().split()))\n\njobs = list(map(int, input().strip().split()))\ntimes = list(map(int, input().strip().split()))\n\ncounts_jobs = {}\nfor job in jobs:\n    if job in counts_jobs:\n        counts_jobs[job] += 1\n    else:\n        counts_jobs[job] = 1\n\ntimes_i = []\nfor i, time in enumerate(times):\n    times_i.append((time, i))\n\ntimes_i.sort()\njobs_left = k-len(counts_jobs.keys())\n\nans = 0\nfor time, i in times_i:\n    if jobs_left == 0:\n        break\n    if counts_jobs[jobs[i]] > 1:\n        ans += time\n        jobs_left -= 1\n        counts_jobs[jobs[i]] -= 1\n\nprint(ans)"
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
