import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 2 2\n1 3 1 2 4 1 2\n') == '3\n'
    assert solve('7 2 2\n1 100 1 100 1 100 1\n') == '-1\n'
    assert solve('1 0 1\n0\n') == '1\n'
    assert solve('6 565 2\n31 76 162 -182 -251 214\n') == '1\n'
    assert solve('1 0 1\n0\n') == '1\n'
    assert solve('1 0 1\n-1000000000\n') == '1\n'
    assert solve('1 100 2\n42\n') == '-1\n'
    assert solve('2 1000000000 1\n-1000000000 1000000000\n') == '2\n'
    assert solve('2 1000000000 2\n-1000000000 1000000000\n') == '-1\n'
    assert solve('10 3 3\n1 1 1 1 1 5 6 7 8 9\n') == '-1\n'
    assert solve('10 3 3\n1 1 1 2 2 5 6 7 8 9\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
