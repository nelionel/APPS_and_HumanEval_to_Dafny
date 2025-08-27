import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['5 5', '2 4 3 2 1']) == ['2']
    assert solve(['5 5', '2 4 9 2 5']) == ['-1']
    print('OK')

if __name__ == '__main__':
    main()
