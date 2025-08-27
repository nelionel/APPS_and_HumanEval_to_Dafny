import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['3+xy-bb3+yx-']) == ['Return']
    assert solve(['3+xy-bb3+xy-']) == ['Continue']
    print('OK')

if __name__ == '__main__':
    main()
