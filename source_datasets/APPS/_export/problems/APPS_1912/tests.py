import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n0 1 1 1\n8 1 9 3\n0 0 0 0\n1000000000 1000000000 1000000000 1000000000\n') == 'No\nYes\nYes\nYes\n'
    assert solve('1\n2 0 0 0\n') == 'Yes\n'
    assert solve('1\n0 2 2 3\n') == 'Yes\n'
    assert solve('1\n3 0 3 3\n') == 'No\n'
    assert solve('1\n1 1 0 101\n') == 'No\n'
    assert solve('1\n0 0 1 2\n') == 'Yes\n'
    assert solve('1\n1 1 0 0\n') == 'No\n'
    assert solve('1\n0 2 2 1\n') == 'Yes\n'
    assert solve('1\n0 2 2 2\n') == 'Yes\n'
    assert solve('1\n1 0 3 1\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
