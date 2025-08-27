import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n11?000\n') == '6 3 2 1 0 0 \n'
    assert solve('5\n01?01\n') == '5 1 0 0 0 \n'
    assert solve('12\n???1??????1?\n') == '12 6 4 3 2 2 1 1 1 1 1 1 \n'
    assert solve('1\n0\n') == '1 \n'
    assert solve('1\n1\n') == '1 \n'
    assert solve('1\n?\n') == '1 \n'
    print('OK')

if __name__ == '__main__':
    main()
