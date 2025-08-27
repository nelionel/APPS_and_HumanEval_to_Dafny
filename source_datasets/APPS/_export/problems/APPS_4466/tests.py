import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('13 3 1\n') == '3\n'
    assert solve('12 3 1\n') == '2\n'
    assert solve('100000 1 1\n') == '49999\n'
    assert solve('64146 123 456\n') == '110\n'
    assert solve('64145 123 456\n') == '109\n'
    print('OK')

if __name__ == '__main__':
    main()
