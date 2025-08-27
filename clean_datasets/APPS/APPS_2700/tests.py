import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['1', '2 3 3 4']) == ['3']
    assert solve(['1', '2 999999 1 1000000']) == ['499998500001']
    print('OK')

if __name__ == '__main__':
    main()
