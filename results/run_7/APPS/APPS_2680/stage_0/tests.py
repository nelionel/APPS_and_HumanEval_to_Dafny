import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['3 3', '1 2 3', '3 2 1', '', '']) == ['2']
    assert solve(['2 1', '1', '1', '', '']) == ['0']
    print('OK')

if __name__ == '__main__':
    main()
