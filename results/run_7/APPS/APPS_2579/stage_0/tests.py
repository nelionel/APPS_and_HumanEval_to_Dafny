import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 10 1 10 1') == 'YES'
    assert solve('1 5 6 10 1') == 'NO'
    print('OK')

if __name__ == '__main__':
    main()
