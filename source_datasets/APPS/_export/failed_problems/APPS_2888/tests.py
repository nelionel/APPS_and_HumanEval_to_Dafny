import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['2 12', '5 10', '', '']) == ['390']
    assert solve(['4 1', '100 1 6 2', '', '']) == ['120']
    print('OK')

if __name__ == '__main__':
    main()
