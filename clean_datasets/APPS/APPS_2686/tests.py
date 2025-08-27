import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['5 5', '1 3', '2 3', '1 2', '3 5', '4 5', '1 4']) == ['3']
    assert solve(['5 3', '1 3', '1 2', '4 5', '1 4']) == ['0']
    print('OK')

if __name__ == '__main__':
    main()
