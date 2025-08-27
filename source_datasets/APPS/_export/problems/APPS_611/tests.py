import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 3\n-1 3\n0 0\n-1 -4\n') == '-2.500000000000000\n'
    assert solve('3 2\n0 2\n5 0\n') == '7.000000000000000\n'
    assert solve('8 8\n-21 -60\n-96 -10\n-4 -19\n-27 -4\n57 -15\n-95 62\n-42 1\n-17 64\n') == '-16.500000000000000\n'
    assert solve('1 1\n0 0\n') == '0.000000000000000\n'
    assert solve('100000 1\n1000 1000\n') == '50000500.000000000000000\n'
    assert solve('11 1\n0 -10\n') == '-27.272727272727273\n'
    assert solve('3 1\n1 -1\n') == '0.333333333333333\n'
    assert solve('1 2\n-1 -1\n-2 -2\n') == '-3.000000000000000\n'
    assert solve('1 2\n0 -1\n0 1\n') == '0.000000000000000\n'
    assert solve('1 1\n1 -2\n') == '1.000000000000000\n'
    assert solve('3 1\n2 -1\n') == '1.333333333333333\n'
    assert solve('3 1\n0 -1\n') == '-0.666666666666667\n'
    assert solve('1 1\n-1000 -1000\n') == '-1000.000000000000000\n'
    assert solve('1 1\n0 -5\n') == '0.000000000000000\n'
    assert solve('15 3\n2 0\n2 -5\n-2 5\n') == '18.333333333333332\n'
    assert solve('9 1\n0 -5\n') == '-11.111111111111111\n'
    assert solve('7 1\n0 -1\n') == '-1.714285714285714\n'
    assert solve('3 1\n-2 -2\n') == '-3.333333333333333\n'
    assert solve('3 1\n5 -5\n') == '1.666666666666667\n'
    assert solve('1 1\n-1 -1\n') == '-1.000000000000000\n'
    print('OK')

if __name__ == '__main__':
    main()
