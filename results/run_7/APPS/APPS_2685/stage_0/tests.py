import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['501?1?', '6 5']) == ['6']
    assert solve(['1001?11?', '5  23']) == ['8']
    print('OK')

if __name__ == '__main__':
    main()
