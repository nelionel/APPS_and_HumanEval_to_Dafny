import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('{a, b, c}\n') == '3\n'
    assert solve('{b, a, b, a}\n') == '2\n'
    assert solve('{}\n') == '0\n'
    assert solve('{a, a, c, b, b, b, c, c, c, c}\n') == '3\n'
    assert solve('{a, c, b, b}\n') == '3\n'
    assert solve('{a, b}\n') == '2\n'
    assert solve('{a}\n') == '1\n'
    assert solve('{b, a, b, a, b, c, c, b, c, b}\n') == '3\n'
    assert solve('{e, g, c, e}\n') == '3\n'
    assert solve('{a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a, a}\n') == '1\n'
    assert solve('{a, a, b}\n') == '2\n'
    assert solve('{a, b, b, b, a, b, a, a, a, a, a, a, b, a, b, a, a, a, a, a, b, a, b, a}\n') == '2\n'
    assert solve('{j, u, a, c, f, w, e, w, x, t, h, p, v, n, i, l, x, n, i, b, u, c, a, a}\n') == '16\n'
    assert solve('{x, i, w, c, p, e, h, z, k, i}\n') == '9\n'
    assert solve('{t, k, o, x, r, d, q, j, k, e, z, w, y, r, z, s, s, e, s, b, k, i}\n') == '15\n'
    assert solve('{y}\n') == '1\n'
    assert solve('{x}\n') == '1\n'
    assert solve('{b, z, a, z}\n') == '3\n'
    assert solve('{z}\n') == '1\n'
    assert solve('{a, z}\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
