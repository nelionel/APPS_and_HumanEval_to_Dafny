import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['2 4', '1 6', '2 5']) == ['11']
    assert solve(['3 3', '1 4', '6 2', '5 3']) == ['9']
    print('OK')

if __name__ == '__main__':
    main()
