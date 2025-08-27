import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['8', '2 4 5 1 7 6 3 8']) == ['4', '1 2 4 1', '3 5 7 3', '6 6', '8 8']
    assert solve(['8', '1 2 3 4 5 6 7 8']) == ['8', '1 1', '2 2', '3 3', '4 4', '5 5', '6 6', '7 7', '8 8']
    print('OK')

if __name__ == '__main__':
    main()
