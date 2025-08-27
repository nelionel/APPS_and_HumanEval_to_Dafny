import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['3 4', '1 3 4']) == ['8 7 4 4']
    assert solve(['3 3', '10 2 7']) == ['19 12 10']
    print('OK')

if __name__ == '__main__':
    main()
