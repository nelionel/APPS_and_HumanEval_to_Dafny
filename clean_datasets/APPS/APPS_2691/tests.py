import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['4  2', 'duud']) == ['4']
    assert solve(['10 1', 'dduddudddu']) == ['6']
    print('OK')

if __name__ == '__main__':
    main()
