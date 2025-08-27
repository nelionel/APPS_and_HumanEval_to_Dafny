import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n><\n1 2\n') == 'FINITE\n'
    assert solve('3\n>><\n2 1 1\n') == 'INFINITE\n'
    assert solve('1\n>\n1000000000\n') == 'FINITE\n'
    assert solve('1\n<\n1000000000\n') == 'FINITE\n'
    assert solve('2\n>>\n1 1\n') == 'FINITE\n'
    assert solve('5\n>><><\n1 2 3 1 2\n') == 'FINITE\n'
    assert solve('5\n>><><\n1 2 2 1 2\n') == 'INFINITE\n'
    assert solve('10\n>>>>>>>>><\n1 1 1 1 1 1 1 1 1 10\n') == 'FINITE\n'
    assert solve('10\n>>>>>>>>><\n1 1 1 1 1 1 1 1 1 5\n') == 'INFINITE\n'
    assert solve('10\n>>>>>>>>><\n1 1 1 1 1 1 1 1 1 1\n') == 'INFINITE\n'
    assert solve('3\n><<\n2 1 1\n') == 'INFINITE\n'
    assert solve('10\n>>>>>>>>>>\n1 1 1 1 1 1 1 1 1 100\n') == 'FINITE\n'
    assert solve('3\n><<\n2 100 2\n') == 'INFINITE\n'
    assert solve('3\n><<\n2 3 2\n') == 'INFINITE\n'
    assert solve('3\n>><\n2 3 2\n') == 'INFINITE\n'
    assert solve('3\n><>\n1 1 1\n') == 'INFINITE\n'
    assert solve('3\n>><\n2 2 2\n') == 'INFINITE\n'
    assert solve('4\n>><<\n2 100 2 100\n') == 'INFINITE\n'
    assert solve('3\n><>\n1 1 3\n') == 'INFINITE\n'
    assert solve('5\n><>>>\n1 1 10 10 10\n') == 'INFINITE\n'
    print('OK')

if __name__ == '__main__':
    main()
