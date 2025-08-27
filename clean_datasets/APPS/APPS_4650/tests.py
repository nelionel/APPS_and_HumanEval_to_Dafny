import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n5\n3 1 2 3 1\n7\n1 1 1 1 1 2 2\n') == '3\n3\n'
    assert solve('1\n5\n3 3 3 3 3\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
