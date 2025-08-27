import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n0 1 0 10\n') == '1\n'
    assert solve('2\n0 0\n') == '2\n'
    assert solve('10\n1 1 3 0 0 0 2 1 0 3\n') == '3\n'
    assert solve('10\n0 0 2 0 0 3 3 2 2 0\n') == '2\n'
    assert solve('1\n0\n') == '1\n'
    assert solve('5\n0 0 0 1 0\n') == '4\n'
    assert solve('6\n3 1 1 0 3 3\n') == '1\n'
    assert solve('8\n0 0 0 1 0 0 1 2\n') == '5\n'
    assert solve('1\n1000000000\n') == '1\n'
    assert solve('2\n1 3\n') == '1\n'
    assert solve('2\n1000000000 1000000000\n') == '1\n'
    assert solve('11\n1 0 0 1 1 3 2 0 0 2 3\n') == '4\n'
    assert solve('1\n1\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
