import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['512 4']) == ['50']
    assert solve(['1000000000 9']) == ['1']
    print('OK')

if __name__ == '__main__':
    main()
