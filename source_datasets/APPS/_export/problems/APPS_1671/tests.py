import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n1 6\n') == '2\n'
    assert solve('7\n10 11 10 11 10 11 11\n') == '0\n'
    assert solve('5\n1 2 3 4 5\n') == '3\n'
    assert solve('10\n0 0 0 0 0 0 0 0 0 0\n') == '0\n'
    assert solve('1\n0\n') == '0\n'
    assert solve('1\n20000\n') == '0\n'
    assert solve('3\n1 10000 20000\n') == '9999\n'
    assert solve('10\n19999 19999 20000 20000 19999 20000 20000 20000 19999 19999\n') == '0\n'
    assert solve('10\n8 5 5 5 6 6 6 6 5 5\n') == '2\n'
    assert solve('2\n10 3\n') == '3\n'
    assert solve('5\n6 5 9 7 6\n') == '2\n'
    assert solve('5\n2 10 20 30 50\n') == '34\n'
    assert solve('7\n2 2 2 2 2 3 4\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
