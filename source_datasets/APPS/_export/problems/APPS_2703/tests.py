import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['5 2', '4 6 5 8 7', '1', '2']) == ['30', '30']
    assert solve(['6 3', '20 10 12 3 30 5', '2', '6', '13']) == ['77', '62', '30']
    print('OK')

if __name__ == '__main__':
    main()
