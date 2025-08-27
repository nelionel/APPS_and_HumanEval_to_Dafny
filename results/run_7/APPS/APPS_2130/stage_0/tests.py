import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 2 3\n') == 'No\n'
    assert solve('6\n4 7 7 12 31 61\n') == 'Yes\n4 12 7 31 7 61 \n'
    assert solve('1\n4\n') == 'Yes\n4 \n'
    assert solve('2\n531 108\n') == 'Yes\n108 531 \n'
    assert solve('5\n3 1 1 7 1\n') == 'Yes\n1 3 1 7 1 \n'
    assert solve('10\n10 1 1 1 1 1 3 6 7 3\n') == 'No\n'
    assert solve('31\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 3 3 3 3 3 3 3 3 7 7 7 7 15 15 31\n') == 'Yes\n1 3 1 7 1 3 1 15 1 3 1 7 1 3 1 31 1 3 1 7 1 3 1 15 1 3 1 7 1 3 1 \n'
    print('OK')

if __name__ == '__main__':
    main()
