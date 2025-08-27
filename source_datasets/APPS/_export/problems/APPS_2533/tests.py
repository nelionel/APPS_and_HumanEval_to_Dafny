import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['3 3', '1 2', '2 3', '3 1']) == ['YES', '1 2', '2 3', '3 1']
    assert solve(['3 2', '1 2', '2 3']) == ['NO']
    assert solve(['5 6', '1 2', '2 3', '3 4', '2 4', '2 5', '1 5']) == ['YES', '1 2', '2 3', '3 4', '4 2', '2 5', '5 1']
    print('OK')

if __name__ == '__main__':
    main()
