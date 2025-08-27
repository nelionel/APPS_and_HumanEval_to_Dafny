import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n1 2 2 1\n4 8 9 2\n') == '3\n12\n'
    assert solve('1\n0 0 0 0\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
