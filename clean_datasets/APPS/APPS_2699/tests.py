import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['2', '3 5']) == ['1 4 10', '2 5 11', '4 10 22', '3 6 12', '1 4 10 22 46', '2 5 11 23 47', '4 10 22 46 94', '3 6 12 24 48']
    assert solve(['1', '4']) == ['1 4 10 22', '2 5 11 23', '4 10 22 46', '3 6 12 24']
    print('OK')

if __name__ == '__main__':
    main()
