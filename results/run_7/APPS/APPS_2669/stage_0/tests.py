import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['3', '10 12 20', '20 25 30']) == ['0  2']
    assert solve(['6', '1 2 0 6 3 7', '2 4 5 7 9 10']) == ['0  1  3  5']
    print('OK')

if __name__ == '__main__':
    main()
