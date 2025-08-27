import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['5 1', '1 1 1 1 1', '1']) == ['5']
    assert solve(['3 3', '3 3 3', '2 8 13']) == ['3', '5', '8']
    print('OK')

if __name__ == '__main__':
    main()
