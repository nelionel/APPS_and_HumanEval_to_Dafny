import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n2 1 5 4 3\n') == '4\n'
    assert solve('5\n3 3 3 3 3\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
