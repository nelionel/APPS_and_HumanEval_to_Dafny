import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['AMBITIOUSNESS']) == ['GOOD']
    assert solve(['COOEY']) == ['-1']
    print('OK')

if __name__ == '__main__':
    main()
