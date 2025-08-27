import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['5', 'T T F F F', 'T T F F F', 'T T T F F', 'F F F T T', 'F F F T T']) == ['2']
    assert solve(['3', 'T T T', 'T T T', 'F F T']) == ['1']
    print('OK')

if __name__ == '__main__':
    main()
