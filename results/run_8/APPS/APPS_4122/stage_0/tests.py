import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1000 6\n-100 -200 -300 125 77 -4\n') == '9\n'
    assert solve('1000000000000 5\n-1 0 0 0 0\n') == '4999999999996\n'
    assert solve('10 4\n-3 -6 5 4\n') == '-1\n'
    assert solve('1 1\n-1\n') == '1\n'
    assert solve('1 1\n-1000000\n') == '1\n'
    assert solve('1000000 2\n-7 4\n') == '666663\n'
    assert solve('1 2\n1 -1\n') == '-1\n'
    assert solve('1 2\n-1 1\n') == '1\n'
    assert solve('1 3\n-1 -1 10\n') == '1\n'
    assert solve('1000 13\n0 0 0 -3 -5 0 0 0 0 -1 -1 0 7\n') == '4301\n'
    assert solve('100 10\n0 -1 -1 -2 -1 -2 2 0 0 0\n') == '195\n'
    assert solve('10 10\n-4 -10 -4 -2 5 2 0 3 0 0\n') == '2\n'
    assert solve('100000 5\n0 0 0 0 0\n') == '-1\n'
    assert solve('1000000 5\n-1 0 0 0 1\n') == '-1\n'
    assert solve('100 10\n-4 3 -5 -5 -2 1 3 6 -10 -9\n') == '45\n'
    assert solve('1000 10\n-4 -5 1 -5 4 -8 0 -7 -8 1\n') == '322\n'
    assert solve('1000000000000 10\n-2 -8 -3 10 4 -8 2 -1 -3 3\n') == '1666666666652\n'
    assert solve('1000000000000 10\n-6 5 -2 -2 -10 -7 -5 -9 -3 -4\n') == '232558139536\n'
    assert solve('1000000000000 10\n8 10 3 0 -4 3 -7 -6 3 -6\n') == '-1\n'
    assert solve('1000000000000 10\n1 -1 6 2 8 3 0 7 -2 5\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
