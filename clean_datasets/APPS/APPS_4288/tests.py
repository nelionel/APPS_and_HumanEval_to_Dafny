import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 7 5\n') == 'Yes\n'
    assert solve('4 4 4\n') == 'No\n'
    assert solve('4 9 6\n') == 'No\n'
    assert solve('3 3 4\n') == 'Yes\n'
    assert solve('1 1 1\n') == 'No\n'
    assert solve('6 1 6\n') == 'Yes\n'
    assert solve('8 8 2\n') == 'Yes\n'
    assert solve('9 1 1\n') == 'Yes\n'
    assert solve('7 8 8\n') == 'Yes\n'
    assert solve('7 2 4\n') == 'No\n'
    assert solve('1 2 3\n') == 'No\n'
    assert solve('9 5 2\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
