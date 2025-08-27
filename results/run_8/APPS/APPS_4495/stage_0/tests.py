import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 8 2\n') == '3\n'
    assert solve('0 5 1\n') == '6\n'
    assert solve('9 9 2\n') == '0\n'
    assert solve('1 1000000000000000000 3\n') == '333333333333333333\n'
    print('OK')

if __name__ == '__main__':
    main()
