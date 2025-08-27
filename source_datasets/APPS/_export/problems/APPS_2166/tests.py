import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n-1 -1 4 3 -1\n') == '2\n'
    assert solve('8\n2 4 5 3 -1 8 -1 6\n') == '1\n'
    assert solve('7\n-1 -1 4 -1 7 1 6\n') == '4\n'
    assert solve('6\n-1 -1 -1 -1 -1 -1\n') == '265\n'
    assert solve('2\n-1 -1\n') == '1\n'
    assert solve('10\n4 10 -1 1 6 8 9 2 -1 -1\n') == '4\n'
    assert solve('20\n-1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1\n') == '927799753\n'
    print('OK')

if __name__ == '__main__':
    main()
