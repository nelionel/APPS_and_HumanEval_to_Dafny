import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['7 3 4', '8 2 3 7 8 1 1']) == ['5']
    assert solve(['8 3 5', '7 2 1 3 6 5 6 2']) == ['5']
    print('OK')

if __name__ == '__main__':
    main()
