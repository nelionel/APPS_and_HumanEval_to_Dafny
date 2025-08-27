import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3\n') == '2 1 3 '
    assert solve('4 1\n') == '1 2 3 4 '
    assert solve('5 6\n') == '-1\n'
    assert solve('100 100\n') == '-1\n'
    assert solve('10000 20001\n') == '-1\n'
    assert solve('10000 30001\n') == '-1\n'
    assert solve('10 17\n') == '3 1 4 6 2 8 5 9 7 10 '
    print('OK')

if __name__ == '__main__':
    main()
