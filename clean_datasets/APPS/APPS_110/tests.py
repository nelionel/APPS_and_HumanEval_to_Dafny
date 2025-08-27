import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n2 2 2 2\n') == '-3 -3 -3 -3 '
    assert solve('1\n0\n') == '0 '
    assert solve('3\n-3 -3 2\n') == '-3 -3 2 '
    assert solve('10\n2 10 6 8 -4 -11 -10 3 -3 8\n') == '-3 -11 -7 -9 -4 -11 -10 -4 -3 -9 '
    assert solve('10\n8 6 3 9 8 7 7 7 7 6\n') == '-9 -7 -4 -10 -9 -8 -8 -8 -8 -7 '
    assert solve('8\n-3 -11 -4 -8 -4 -5 -3 -2\n') == '-3 -11 -4 -8 -4 -5 -3 -2 '
    assert solve('10\n6 1 -11 -10 -9 -8 8 -1 -10 1\n') == '-7 -2 -11 -10 -9 -8 -9 -1 -10 -2 '
    assert solve('6\n10 -11 -8 -11 -11 10\n') == '-11 -11 -8 -11 -11 -11 '
    assert solve('3\n-2 -3 -4\n') == '-2 -3 3 '
    assert solve('5\n0 0 0 -4 -3\n') == '-1 -1 -1 3 -3 '
    assert solve('1\n-3\n') == '2 '
    assert solve('3\n-10 1 2\n') == '9 -2 -3 '
    assert solve('2\n0 0\n') == '-1 -1 '
    assert solve('3\n-1 -1 -1\n') == '0 -1 -1 '
    assert solve('3\n0 0 1\n') == '-1 -1 1 '
    assert solve('3\n-9 0 0\n') == '8 -1 -1 '
    assert solve('3\n0 -6 4\n') == '-1 5 -5 '
    assert solve('5\n-1 -1 -1 2 2\n') == '-1 -1 -1 2 -3 '
    assert solve('1\n-1\n') == '0 '
    assert solve('3\n-5 -1 1\n') == '4 -1 -2 '
    print('OK')

if __name__ == '__main__':
    main()
