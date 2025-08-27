import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['3', '3 4', '3 3', '3 2']) == ['1', '6', '2']
    assert solve(['1', '64 11047805202224836936']) == ['1337369305470044825']
    print('OK')

if __name__ == '__main__':
    main()
