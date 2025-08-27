import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n2 0 2\n') == '1\n'
    assert solve('5 3\n1 0 0 4 1\n') == '2\n'
    assert solve('1 1\n0\n') == '0\n'
    assert solve('2 1\n0 0\n') == '1\n'
    assert solve('2 1\n0 1\n') == '0\n'
    assert solve('2 1\n1 0\n') == '2\n'
    assert solve('2 1\n1 1\n') == '1\n'
    assert solve('2 2\n0 0\n') == '1\n'
    assert solve('2 2\n0 1\n') == '2\n'
    assert solve('9 1\n0 1 1 1 1 1 6 7 8\n') == '3\n'
    assert solve('9 1\n0 1 1 1 1 5 6 7 8\n') == '3\n'
    assert solve('6 1\n0 1 2 2 0 0\n') == '2\n'
    assert solve('2 2\n1 1\n') == '1\n'
    assert solve('2 2\n1 0\n') == '0\n'
    assert solve('3 1\n0 1 2\n') == '0\n'
    assert solve('3 1\n2 1 1\n') == '1\n'
    assert solve('3 1\n0 0 2\n') == '1\n'
    assert solve('3 2\n2 0 1\n') == '0\n'
    assert solve('3 2\n2 2 1\n') == '1\n'
    assert solve('3 2\n2 1 1\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
