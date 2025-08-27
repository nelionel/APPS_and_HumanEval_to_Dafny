import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['8', '2', '/']) == ['4.0']
    assert solve(['5', '3', '+']) == ['8']
    print('OK')

if __name__ == '__main__':
    main()
