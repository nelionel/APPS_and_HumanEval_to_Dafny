import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n2 4 1 5 3\n') == '4\n2\n3\n1\n'
    assert solve('5\n5 4 3 2 1\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
