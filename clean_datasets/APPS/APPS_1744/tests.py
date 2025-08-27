import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 15\n1 2 3 4 5 6 7\n') == '0 0 0 0 0 2 3 '
    assert solve('5 100\n80 40 40 40 60\n') == '0 1 1 2 3 '
    assert solve('1 1\n1\n') == '0 '
    assert solve('1 20000000\n100\n') == '0 '
    assert solve('1 100\n100\n') == '0 '
    assert solve('2 100\n100 100\n') == '0 1 '
    assert solve('2 100\n1 100\n') == '0 1 '
    assert solve('2 100\n1 99\n') == '0 0 '
    assert solve('3 299\n100 100 100\n') == '0 0 1 '
    assert solve('10 50\n9 9 9 9 9 9 9 9 9 9\n') == '0 0 0 0 0 1 2 3 4 5 '
    assert solve('10 50\n10 10 10 10 10 10 10 10 10 10\n') == '0 0 0 0 0 1 2 3 4 5 '
    assert solve('8 2\n1 1 1 1 1 1 1 1\n') == '0 0 1 2 3 4 5 6 '
    print('OK')

if __name__ == '__main__':
    main()
