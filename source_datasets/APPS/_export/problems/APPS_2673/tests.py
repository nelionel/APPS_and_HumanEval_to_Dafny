import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['01234567890']) == ['1']
    assert solve(['012134444444443']) == ['4']
    print('OK')

if __name__ == '__main__':
    main()
