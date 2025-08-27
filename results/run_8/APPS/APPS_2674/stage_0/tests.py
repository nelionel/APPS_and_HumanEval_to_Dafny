import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['123']) == ['Exclusive']
    assert solve(['111']) == ['Inclusive']
    print('OK')

if __name__ == '__main__':
    main()
