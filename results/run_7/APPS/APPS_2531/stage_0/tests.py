import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['6', '3', '7', '10', '17', '22', '15']) == ['1']
    assert solve(['5', '3', '7', '10', '3', '18']) == ['2']
    assert solve(['5', '3', '8', '11', '17', '30']) == ['0']
    print('OK')

if __name__ == '__main__':
    main()
