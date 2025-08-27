import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5') == '[0, 1, 1, 8, 27]'
    assert solve('6') == '[0, 1, 1, 8, 27, 125]'
    print('OK')

if __name__ == '__main__':
    main()
