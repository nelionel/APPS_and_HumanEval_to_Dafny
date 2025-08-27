import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 6 2 3 3\n1 2 1 3\n1 4 3 4\n1 2 2 3\n') == '1\n4\n2\n'
    assert solve('1 1 1 1 1\n1 1 1 1\n') == '0\n'
    assert solve('100000000 100000000 100000000 100000000 1\n100000000 100000000 100000000 1\n') == '99999999\n'
    print('OK')

if __name__ == '__main__':
    main()
