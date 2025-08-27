import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 4 0\n2 1 2\n') == 'Yes\n'
    assert solve('5 6 1\n2 7 2\n') == 'No\n'
    assert solve('3 3 3\n2 2 2\n') == 'Yes\n'
    assert solve('0 0 0\n0 0 0\n') == 'Yes\n'
    assert solve('0 0 0\n0 0 1\n') == 'No\n'
    assert solve('0 1 0\n0 0 0\n') == 'Yes\n'
    assert solve('1 0 0\n1 0 0\n') == 'Yes\n'
    assert solve('2 2 1\n1 1 2\n') == 'No\n'
    assert solve('1 3 1\n2 1 1\n') == 'Yes\n'
    assert solve('1000000 1000000 1000000\n1000000 1000000 1000000\n') == 'Yes\n'
    assert solve('1000000 500000 500000\n0 750000 750000\n') == 'Yes\n'
    assert solve('500000 1000000 500000\n750001 0 750000\n') == 'No\n'
    assert solve('499999 500000 1000000\n750000 750000 0\n') == 'No\n'
    assert solve('500000 500000 0\n0 0 500000\n') == 'Yes\n'
    assert solve('0 500001 499999\n500000 0 0\n') == 'No\n'
    assert solve('1000000 500000 1000000\n500000 1000000 500000\n') == 'Yes\n'
    assert solve('1000000 1000000 499999\n500000 500000 1000000\n') == 'No\n'
    assert solve('500000 1000000 1000000\n1000000 500001 500000\n') == 'No\n'
    assert solve('1000000 500000 500000\n0 1000000 500000\n') == 'Yes\n'
    assert solve('500000 500000 1000000\n500001 1000000 0\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
