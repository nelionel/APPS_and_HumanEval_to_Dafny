import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['3', '3 3', 'XOX', 'O.O', 'XOX', '3 1', '...', '...', '...', '3 2', '...', '...', '...', '', '', '']) == ['YES', 'YES', 'NO']
    assert solve(['1', '4 4', 'XOXO', 'OX..', 'XO..', 'OXOX', '', '']) == ['YES']
    print('OK')

if __name__ == '__main__':
    main()
