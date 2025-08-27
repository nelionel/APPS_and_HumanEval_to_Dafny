import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['10 5', '10', '12', '8', '11', '11', '10', '12', '15', '13', '10']) == ['9']
    assert solve(['10 6', '10', '12', '8', '11', '11', '10', '12', '15', '13', '10']) == ['10']
    print('OK')

if __name__ == '__main__':
    main()
