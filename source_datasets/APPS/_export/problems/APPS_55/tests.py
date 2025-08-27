import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('23 5\n') == 'Yes\n3 3 2 1 0 \n'
    assert solve('13 2\n') == 'No\n'
    assert solve('1 2\n') == 'Yes\n-1 -1 \n'
    assert solve('1 1\n') == 'Yes\n0 \n'
    assert solve('7 2\n') == 'No\n'
    assert solve('7 3\n') == 'Yes\n2 1 0 \n'
    assert solve('7 4\n') == 'Yes\n1 1 1 0 \n'
    assert solve('521325125150442808 10\n') == 'No\n'
    assert solve('1 4\n') == 'Yes\n-2 -2 -2 -2 \n'
    assert solve('9 4\n') == 'Yes\n2 2 -1 -1 \n'
    assert solve('3 4\n') == 'Yes\n0 0 -1 -1 \n'
    assert solve('144 4\n') == 'Yes\n6 6 3 3 \n'
    assert solve('59 4\n') == 'No\n'
    assert solve('78 4\n') == 'Yes\n6 3 2 1 \n'
    assert solve('192 4\n') == 'Yes\n6 6 5 5 \n'
    assert solve('107 4\n') == 'No\n'
    assert solve('552 5\n') == 'Yes\n8 8 5 2 2 \n'
    assert solve('680 5\n') == 'Yes\n8 8 7 5 3 \n'
    assert solve('808 5\n') == 'Yes\n8 8 8 5 3 \n'
    assert solve('1528 5\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
