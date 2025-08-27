import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['4 4 1', '3 2 1 3', '']) == ['YES', '6']
    assert solve(['5 5 2', '5 1 1 2', '4 4 1 2', '']) == ['YES', '8']
    print('OK')

if __name__ == '__main__':
    main()
