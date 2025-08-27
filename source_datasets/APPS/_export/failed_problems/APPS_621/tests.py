import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('11\n1 2 3 -4 -5 -6 5 -5 -6 -7 6\n') == '3\n5 3 3 '
    assert solve('5\n0 -1 100 -1 0\n') == '1\n5 '
    assert solve('1\n0\n') == '1\n1 '
    assert solve('1\n-1\n') == '1\n1 '
    assert solve('2\n0 0\n') == '1\n2 '
    assert solve('2\n-2 2\n') == '1\n2 '
    assert solve('2\n-2 -1\n') == '1\n2 '
    assert solve('12\n1 -12 -5 -8 0 -8 -1 -1 -6 12 -9 12\n') == '4\n3 3 2 4 '
    assert solve('4\n1 2 0 3\n') == '1\n4 '
    assert solve('4\n4 -3 3 3\n') == '1\n4 '
    assert solve('4\n0 -3 4 -3\n') == '1\n4 '
    assert solve('4\n-3 -2 4 -3\n') == '2\n1 3 '
    assert solve('4\n-3 -2 -1 -4\n') == '2\n2 2 '
    assert solve('5\n-2 -2 4 0 -1\n') == '2\n1 4 '
    assert solve('5\n-5 -3 -1 2 -1\n') == '2\n2 3 '
    assert solve('5\n-3 -2 -3 -2 -3\n') == '3\n1 2 2 '
    assert solve('10\n0 5 2 3 10 9 4 9 9 3\n') == '1\n10 '
    assert solve('10\n10 2 1 2 9 10 7 4 -4 5\n') == '1\n10 '
    assert solve('10\n1 -3 1 10 -7 -6 7 0 -5 3\n') == '2\n5 5 '
    assert solve('10\n6 5 -10 -4 -3 -7 5 -2 -6 -10\n') == '4\n3 2 3 2 '
    print('OK')

if __name__ == '__main__':
    main()
