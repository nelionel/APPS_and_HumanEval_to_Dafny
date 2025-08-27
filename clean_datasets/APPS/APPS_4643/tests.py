import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3 1 2\n') == '1 2 3 \n'
    assert solve('10 54 100 27 1 33 27 80 49 27 6\n') == '1 6 27 27 27 33 49 54 80 100 \n'
    print('OK')

if __name__ == '__main__':
    main()
