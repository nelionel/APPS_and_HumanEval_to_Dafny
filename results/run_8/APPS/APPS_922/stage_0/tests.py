import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 8\n4 4\n') == '3 3 '
    assert solve('1 3\n5\n') == '4 '
    assert solve('2 3\n2 3\n') == '0 1 '
    assert solve('1 1\n3\n') == '2 '
    assert solve('1 2\n3\n') == '2 '
    assert solve('2 2\n2 3\n') == '1 2 '
    assert solve('2 4\n2 3\n') == '0 1 '
    assert solve('3 3\n5 1 5\n') == '4 0 4 '
    assert solve('3 4\n5 1 5\n') == '3 0 3 '
    assert solve('3 5\n5 1 5\n') == '2 0 2 '
    assert solve('3 6\n5 1 5\n') == '1 0 1 '
    assert solve('3 7\n5 1 5\n') == '0 0 0 '
    assert solve('3 8\n5 1 5\n') == '1 0 1 '
    assert solve('3 5\n1 2 100\n') == '0 0 98 '
    assert solve('10 20\n1 1 1 1 5 100 1 1 1 1\n') == '0 0 0 0 0 95 0 0 0 0 '
    assert solve('5 50\n1 1 1 1 1000000\n') == '0 0 0 0 999999 '
    assert solve('5 50\n2 2 2 2 1000000\n') == '0 0 0 0 999995 '
    assert solve('5 50\n10 10 10 10 1000000\n') == '0 0 0 0 999963 '
    assert solve('10 19\n1 5 6 1 6 4 1 2 9 5\n') == '0 0 0 0 0 0 0 0 0 0 '
    assert solve('10 40\n1 5 6 1 6 4 1 2 9 5\n') == '0 4 5 0 5 3 0 1 8 4 '
    print('OK')

if __name__ == '__main__':
    main()
