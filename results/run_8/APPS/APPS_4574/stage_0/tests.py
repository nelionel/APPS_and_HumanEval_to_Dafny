import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n3 1 2 4 2 1\n') == '2\n'
    assert solve('4\n1 2 3 4\n') == '0\n'
    assert solve('10\n3 3 3 3 4 4 4 5 5 5\n') == '20\n'
    print('OK')

if __name__ == '__main__':
    main()
