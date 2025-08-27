import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n1 2 3\n12 34 56\n') == '1\n11\n'
    assert solve('1\n2434 2442 14\n') == '1\n'
    assert solve('1\n10 20 10\n') == '1\n'
    assert solve('1\n3 4 5\n') == '1\n'
    assert solve('1\n2 1 2\n') == '1\n'
    assert solve('1\n5 4 3\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
