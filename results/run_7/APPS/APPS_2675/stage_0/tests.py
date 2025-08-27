import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['1 1', '1 2', '2 1', '']) == ['1']
    assert solve(['1 2', '1 2', '2 1', '1 2', '']) == ['1']
    print('OK')

if __name__ == '__main__':
    main()
