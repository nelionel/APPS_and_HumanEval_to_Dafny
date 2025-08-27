import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n3 8 5 1\n') == 'Yes\n'
    assert solve('4\n3 8 4 1\n') == 'No\n'
    assert solve('10\n1 8 10 5 8 12 34 100 11 3\n') == 'No\n'
    assert solve('4\n75 26 45 72\n') == 'Yes\n'
    assert solve('3\n24 24 47\n') == 'Yes\n'
    assert solve('5\n100 26 24 26 24\n') == 'No\n'
    assert solve('8\n11 9 11 8 11 72 8 13\n') == 'No\n'
    assert solve('10\n72 91 66 75 90 52 94 1 87 59\n') == 'Yes\n'
    assert solve('10\n3 1 23 3 2 2 5 3 3 2\n') == 'Yes\n'
    assert solve('10\n6 35 3 5 6 1 3 3 3 5\n') == 'No\n'
    assert solve('10\n10 11 6 84 9 7 12 10 12 6\n') == 'No\n'
    assert solve('3\n50 51 100\n') == 'Yes\n'
    assert solve('3\n51 50 100\n') == 'Yes\n'
    assert solve('3\n100 51 50\n') == 'Yes\n'
    assert solve('3\n100 50 50\n') == 'No\n'
    assert solve('10\n11 11 11 11 99 11 11 11 11 11\n') == 'No\n'
    assert solve('10\n100 100 1 1 1 1 1 1 1 1\n') == 'Yes\n'
    assert solve('10\n100 100 100 100 100 100 100 100 100 100\n') == 'Yes\n'
    print('OK')

if __name__ == '__main__':
    main()
