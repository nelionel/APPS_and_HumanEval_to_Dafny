import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 2 2 2 1\n2 4\n5 1\n3\n') == '12\n'
    assert solve('2 2 2 2 2\n8 6\n9 1\n2 1\n') == '25\n'
    assert solve('2 2 4 4 4\n11 12 13 14\n21 22 23 24\n1 2 3 4\n') == '74\n'
    print('OK')

if __name__ == '__main__':
    main()
