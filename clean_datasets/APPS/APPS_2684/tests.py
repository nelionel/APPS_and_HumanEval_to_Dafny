import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['5', 'abbba']) == ['5', 'abbba']
    assert solve(['12', 'abcbcabbacba']) == ['8', 'bcabbacb']
    print('OK')

if __name__ == '__main__':
    main()
