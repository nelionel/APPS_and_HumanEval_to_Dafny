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
        _SRC = "#!/usr/bin/env python3\n\n\n\ndef addmod(left, right, modulo=1000000007):\n    res = left + right\n    if res >= modulo:\n        res -= modulo\n    return res\n\ndef counter(a, m, d):\n    res = [0, ] * (2*m)\n    res[0] = 1\n    shift = 1\n    for pos in range(len(a), 0, -1):\n        ptype = pos & 1\n        cur = int(a[pos-1])\n        tres = [0, ] * (2*m)\n        for i in range(10):\n            if ptype==1 and i == d:\n                continue\n            if ptype==0 and i != d:\n                continue\n            k = (i * shift) % m\n            for j in range(m):\n                k2 = k*2\n                j2 = j*2\n                if i < cur:\n                    tres[k2+0] = addmod(tres[k2+0], addmod(res[j2+0], res[j2+1]))\n                elif i == cur:\n                    tres[k2+0] = addmod(tres[k2+0], res[j2+0])\n                    tres[k2+1] = addmod(tres[k2+1], res[j2+1])\n                else:\n                    tres[k2+1] = addmod(tres[k2+1], addmod(res[j2+0], res[j2+1]))\n                k = k+1 if k+1<m else 0\n        res = tres\n        shift = (shift * 10) % m\n    return res[0]\n\n\ndef solver(ifs):\n    m, d = list(map(int, ifs.readline().split()))\n    a = ifs.readline().strip()\n    b = ifs.readline().strip()\n    res = counter(b, m, d)\n    if a != '0':\n        a = str(int(a) - 1)\n        if len(a) < len(b):\n            a = '0' + a\n        modulo = 1000000007\n        res = addmod(res, modulo - counter(a, m, d))\n    print(res)\n\ndef main():\n    import sys\n    if sys.version_info.major == 3:\n        from io import StringIO as StreamIO\n    else:\n         from io import BytesIO as StreamIO\n    \n    with StreamIO(sys.stdin.read()) as ifs, StreamIO() as ofs:\n        _stdout = sys.stdout\n        sys.stdout = ofs\n        solver(ifs)\n        sys.stdout = _stdout\n        sys.stdout.write(ofs.getvalue())\n    return 0\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
