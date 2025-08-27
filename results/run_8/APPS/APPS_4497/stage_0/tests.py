import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\n') == '4\n'
    assert solve('32\n') == '32\n'
    assert solve('1\n') == '1\n'
    assert solve('100\n') == '64\n'
    print('OK')

if __name__ == '__main__':
    main()
