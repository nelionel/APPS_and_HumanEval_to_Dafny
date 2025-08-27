import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['2 3', '9 8 8', '2 6 11']) == ['8']
    assert solve(['3 3', '9 8 11', '2 6 34', '5 9 11']) == ['GUESS']
    assert solve(['2 2', '10 10', '10 10']) == ['10']
    print('OK')

if __name__ == '__main__':
    main()
