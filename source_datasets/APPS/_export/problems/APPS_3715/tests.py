import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 3 2 0\n') == '2\n'
    assert solve('7\n1 3 3 2 1 2 3\n') == '0\n'
    assert solve('2\n2 2\n') == '1\n'
    assert solve('1\n0\n') == '1\n'
    assert solve('10\n0 0 1 1 0 0 0 0 1 0\n') == '8\n'
    assert solve('100\n3 2 3 3 3 2 3 1 3 2 2 3 2 3 3 3 3 3 3 1 2 2 3 1 3 3 2 2 2 3 1 0 3 3 3 2 3 3 1 1 3 1 3 3 3 1 3 1 3 0 1 3 2 3 2 1 1 3 2 3 3 3 2 3 1 3 3 3 3 2 2 2 1 3 1 3 3 3 3 1 3 2 3 3 0 3 3 3 3 3 1 0 2 1 3 3 0 2 3 3\n') == '16\n'
    assert solve('10\n2 3 0 1 3 1 2 2 1 0\n') == '3\n'
    assert solve('45\n3 3 2 3 2 3 3 3 0 3 3 3 3 3 3 3 1 3 2 3 2 3 2 2 2 3 2 3 3 3 3 3 1 2 3 3 2 2 2 3 3 3 3 1 3\n') == '6\n'
    assert solve('1\n1\n') == '0\n'
    assert solve('1\n2\n') == '0\n'
    assert solve('1\n3\n') == '0\n'
    assert solve('2\n1 1\n') == '1\n'
    assert solve('2\n1 3\n') == '0\n'
    assert solve('2\n0 1\n') == '1\n'
    assert solve('2\n0 0\n') == '2\n'
    assert solve('2\n3 3\n') == '0\n'
    assert solve('3\n3 3 3\n') == '0\n'
    assert solve('2\n3 2\n') == '0\n'
    assert solve('2\n0 2\n') == '1\n'
    assert solve('10\n2 2 3 3 3 3 2 1 3 2\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
