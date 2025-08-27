import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 3 2\n-100 2 3\n') == '3\n'
    assert solve('5\n2 1 4 3 5\n2 2 2 3 4\n') == '19\n'
    assert solve('2\n2 1\n-3 0\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
