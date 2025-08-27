import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8\n1 1 2 2 3 2 5\n') == '1 2 5 8 '
    assert solve('6\n1 2 3 4 5\n') == '1 2 3 4 5 6 '
    assert solve('7\n1 1 2 3 4 3\n') == '1 3 7 '
    assert solve('2\n1\n') == '1 2 '
    assert solve('3\n1 2\n') == '1 2 3 '
    assert solve('3\n1 1\n') == '1 3 '
    assert solve('3\n1 2\n') == '1 2 3 '
    assert solve('2\n1\n') == '1 2 '
    assert solve('2\n1\n') == '1 2 '
    assert solve('4\n1 2 2\n') == '1 2 4 '
    assert solve('4\n1 1 2\n') == '1 2 4 '
    assert solve('4\n1 2 3\n') == '1 2 3 4 '
    assert solve('5\n1 1 2 1\n') == '1 5 '
    assert solve('5\n1 2 1 2\n') == '1 2 5 '
    assert solve('5\n1 2 2 4\n') == '1 2 4 5 '
    assert solve('6\n1 1 1 2 2\n') == '1 2 6 '
    assert solve('6\n1 1 1 4 1\n') == '1 6 '
    assert solve('6\n1 2 3 4 5\n') == '1 2 3 4 5 6 '
    assert solve('7\n1 1 3 4 1 2\n') == '1 2 7 '
    assert solve('7\n1 1 1 1 1 2\n') == '1 2 7 '
    print('OK')

if __name__ == '__main__':
    main()
