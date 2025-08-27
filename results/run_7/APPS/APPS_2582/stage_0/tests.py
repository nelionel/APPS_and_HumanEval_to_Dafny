import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n3 4 1 5 2\n') == '2\n'
    assert solve('3\n1 3 2\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
