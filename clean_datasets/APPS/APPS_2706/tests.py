import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['6', '2', '3', '2', '-1', '-1', '1', '-1']) == ['3', '3', '2']
    assert solve(['10', '5', '3', '6', '1', '4', '2', '9', '3', '1', '0', '-1']) == ['3']
    print('OK')

if __name__ == '__main__':
    main()
