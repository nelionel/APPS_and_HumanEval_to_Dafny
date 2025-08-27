import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['6', '1 0 2 3 0 4']) == ['2']
    assert solve(['1', '0']) == ['0']
    assert solve(['3', '1 0 1']) == ['1']
    print('OK')

if __name__ == '__main__':
    main()
