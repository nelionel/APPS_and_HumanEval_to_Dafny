import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['3 1', '0 1 2', '', '']) == ['2']
    assert solve(['10 3', '0 1 2 3 4 0 1 2 5 3', '', '']) == ['379']
    print('OK')

if __name__ == '__main__':
    main()
