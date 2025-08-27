import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['1 2', '1', '1', '2']) == ['Yes', 'No']
    assert solve(['2 4', '1 3', '1', '2', '3', '4']) == ['Yes', 'Yes', 'Yes', 'No']
    print('OK')

if __name__ == '__main__':
    main()
