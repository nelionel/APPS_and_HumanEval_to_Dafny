import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['2', '3 5', '3 3']) == ['1']
    assert solve(['3', '6 9', '3 5', '4 8']) == ['2']
    print('OK')

if __name__ == '__main__':
    main()
