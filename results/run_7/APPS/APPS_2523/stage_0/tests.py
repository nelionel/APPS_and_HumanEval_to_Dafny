import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('010\n') == '2\n'
    assert solve('100000000\n') == '8\n'
    assert solve('00001111\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
