import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['3', '0 0', '2 2', '3 3']) == ['2']
    assert solve(['5', '0 0', '100 100', '200 200', '100 0', '0 100']) == ['0']
    print('OK')

if __name__ == '__main__':
    main()
