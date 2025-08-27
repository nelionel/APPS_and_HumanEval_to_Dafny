import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 5 2 7\n') == '15\n'
    assert solve('100 600 200 300\n') == '60000\n'
    print('OK')

if __name__ == '__main__':
    main()
