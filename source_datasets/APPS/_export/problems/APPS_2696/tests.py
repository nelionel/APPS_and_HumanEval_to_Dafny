import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['4', '3 3 8 8']) == ['3']
    assert solve(['4', '2 8 7 3']) == ['4']
    print('OK')

if __name__ == '__main__':
    main()
