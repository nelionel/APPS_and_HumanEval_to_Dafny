import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['30 120.00', '', '']) == ['89.50']
    assert solve(['42 120.00', '', '']) == ['120.00']
    assert solve(['300 120.00', '', '']) == ['120.00']
    print('OK')

if __name__ == '__main__':
    main()
