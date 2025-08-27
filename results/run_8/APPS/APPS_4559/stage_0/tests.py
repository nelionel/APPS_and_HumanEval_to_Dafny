import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n1000000000 1000000000\n') == '1000000000000000000\n'
    assert solve('3\n101 9901 999999000001\n') == '-1\n'
    assert solve('31\n4 1 5 9 2 6 5 3 5 8 9 7 9 3 2 3 8 4 6 2 6 4 3 3 8 3 2 7 9 5 0\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
