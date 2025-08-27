import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['3 2', '1 2', '4 5', '7 0', '2', '1 2', '2 2', '']) == ['9']
    assert solve(['1 3', '1 2 3', '2', '1 3', '3 1', '']) == ['-1']
    assert solve(['1 3', '1 2 3', '2', '1 1', '3 1', '']) == ['4']
    print('OK')

if __name__ == '__main__':
    main()
