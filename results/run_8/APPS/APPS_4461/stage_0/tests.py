import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 5\n') == '0\n'
    assert solve('4 5\n') == '2\n'
    assert solve('5 5\n') == '4\n'
    assert solve('100000 2\n') == '1\n'
    assert solve('100000 100000\n') == '50000\n'
    print('OK')

if __name__ == '__main__':
    main()
