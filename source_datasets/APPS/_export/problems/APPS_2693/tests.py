import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['11 48 3']) == ['3 4 4']
    assert solve(['11 100 3']) == ['NO']
    print('OK')

if __name__ == '__main__':
    main()
