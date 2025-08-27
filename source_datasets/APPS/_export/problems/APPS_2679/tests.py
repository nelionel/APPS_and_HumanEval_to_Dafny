import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['9', '-1 2 3 4 -3 -5 6 7 1']) == ['23']
    assert solve(['6', '-10 -1 -30 -40 -3 -11']) == ['-4']
    print('OK')

if __name__ == '__main__':
    main()
