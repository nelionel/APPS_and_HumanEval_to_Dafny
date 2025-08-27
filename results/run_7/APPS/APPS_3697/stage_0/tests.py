import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 1 5 4\n1 2 1 3\n') == '1 3 3 '
    assert solve('3 1 5 3\n1 3 1\n') == '2 3 2 '
    assert solve('3 2 5 3\n1 3 1\n') == '1 2 2 '
    assert solve('1 1 1 1\n1\n') == '1 '
    assert solve('1 1 1 1\n1\n') == '1 '
    assert solve('1 1 2 2\n1 1\n') == '1 '
    assert solve('1 1 2 1\n1\n') == '1 '
    assert solve('1 1 1 1\n1\n') == '1 '
    assert solve('1 1 3 3\n1 1 1\n') == '1 '
    assert solve('1 1 1 1\n1\n') == '1 '
    assert solve('1 1 3 3\n1 1 1\n') == '1 '
    assert solve('1 1 5 4\n1 1 1 1\n') == '1 '
    assert solve('1 1 4 2\n1 1\n') == '1 '
    assert solve('1 1 1 1\n1\n') == '1 '
    assert solve('1 1 3 3\n1 1 1\n') == '1 '
    assert solve('2 1 1 1\n2\n') == '3 1 '
    assert solve('2 2 1 1\n1\n') == '1 3 '
    assert solve('1 1 2 1\n1\n') == '1 '
    assert solve('1 1 2 1\n1\n') == '1 '
    assert solve('2 1 1 1\n1\n') == '1 3 '
    print('OK')

if __name__ == '__main__':
    main()
