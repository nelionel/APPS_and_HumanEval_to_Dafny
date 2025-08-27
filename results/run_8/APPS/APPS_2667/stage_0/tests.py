import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['5', '7 4 1 1 2', '', '']) == ['YES']
    assert solve(['5', '1 1 1 1 1', '', '']) == ['NO']
    print('OK')

if __name__ == '__main__':
    main()
