import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['1', '3 2']) == ['2']
    assert solve(['1', '11 2']) == ['6']
    print('OK')

if __name__ == '__main__':
    main()
