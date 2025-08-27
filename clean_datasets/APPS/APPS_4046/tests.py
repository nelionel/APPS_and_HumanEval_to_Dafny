import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n-2 1\n') == '3 1 2 '
    assert solve('5\n1 1 1 1\n') == '1 2 3 4 5 '
    assert solve('4\n-1 2 2\n') == '-1\n'
    assert solve('3\n-1 1\n') == '-1\n'
    assert solve('3\n2 1\n') == '-1\n'
    assert solve('3\n1 0\n') == '-1\n'
    assert solve('3\n1 -1\n') == '-1\n'
    assert solve('3\n-1 -2\n') == '-1\n'
    assert solve('3\n-2 2\n') == '-1\n'
    assert solve('4\n2 -3 -3\n') == '-1\n'
    assert solve('4\n1 3 -3\n') == '-1\n'
    assert solve('4\n-3 1 -2\n') == '-1\n'
    assert solve('4\n0 3 0\n') == '-1\n'
    assert solve('4\n-1 -1 1\n') == '-1\n'
    assert solve('4\n2 1 1\n') == '-1\n'
    assert solve('5\n-2 1 4 -2\n') == '-1\n'
    assert solve('5\n-3 1 0 0\n') == '-1\n'
    assert solve('5\n1 2 -3 -3\n') == '-1\n'
    assert solve('5\n0 2 -3 -1\n') == '-1\n'
    assert solve('5\n4 2 2 2\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
