import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 4\n1 2 3 4\n') == '3 4 6 5 \n'
    assert solve('5 5\n2 1 5 3 5\n') == '9 8 12 6 8 \n'
    assert solve('2 10\n1 2 1 1 2 2 2 2 2 2\n') == '3 3 \n'
    print('OK')

if __name__ == '__main__':
    main()
