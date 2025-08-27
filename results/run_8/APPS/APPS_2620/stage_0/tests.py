import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 4\n1 2 4\n2 3\n1 1 2\n1 3 4\n') == '9\n4\n6\n'
    assert solve('2 3\n1 1 2\n2 1\n1 2 2\n') == '3\n1\n'
    print('OK')

if __name__ == '__main__':
    main()
