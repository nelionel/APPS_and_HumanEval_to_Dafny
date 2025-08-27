import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['1', '1 1', '1 1\t', '\t\t\t\t\t0', '1', '1 1', '1 5', '\t\t\t\t\t-1', '2', '5', '']) == ['1', '1 1', '1 1\t', '\t\t\t\t\t0', '1', '1 1', '1 5', '\t\t\t\t\t-1', '2', '5']
    assert solve(['1', '3 1 2 5', '0', '\t\t\t\t\t4', '1', '0', '1 2', '\t\t\t\t\t-1', '1', '0', '1 5', '\t\t\t\t\t-2', '2', '5', '']) == ['1', '3 1 2 5', '0', '\t\t\t\t\t4', '1', '0', '1 2', '\t\t\t\t\t-1', '1', '0', '1 5', '\t\t\t\t\t-2', '2', '5']
    print('OK')

if __name__ == '__main__':
    main()
