import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n10\n2\n') == '4\n'
    assert solve('2\n9\n3 6\n') == '12\n'
    assert solve('5\n20\n11 12 9 17 12\n') == '74\n'
    print('OK')

if __name__ == '__main__':
    main()
