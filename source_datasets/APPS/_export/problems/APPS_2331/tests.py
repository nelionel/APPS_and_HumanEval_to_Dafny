import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n10 10\n1 10\n6 9\n7 3\n') == 'Infinite\nFinite\nInfinite\nFinite\n'
    assert solve('1\n863 863\n') == 'Infinite\n'
    assert solve('1\n8831 8831\n') == 'Infinite\n'
    assert solve('1\n1489 1489\n') == 'Infinite\n'
    print('OK')

if __name__ == '__main__':
    main()
