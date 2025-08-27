import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3\n0 1 0\n0 1 0\n1 0 0\n1 0 0\n1 0 0\n1 0 0\n') == 'Yes\n'
    assert solve('6 7\n0 0 1 1 0 0 1\n0 1 0 0 1 0 1\n0 0 0 1 0 0 1\n1 0 1 0 1 0 0\n0 1 0 0 1 0 1\n0 1 0 1 0 0 1\n1 1 0 1 0 1 1\n0 1 1 0 1 0 0\n1 1 0 1 0 0 1\n1 0 1 0 0 1 0\n0 1 1 0 1 0 0\n0 1 1 1 1 0 1\n') == 'Yes\n'
    assert solve('3 4\n0 1 0 1\n1 0 1 0\n0 1 0 1\n1 1 1 1\n1 1 1 1\n1 1 1 1\n') == 'No\n'
    assert solve('2 1\n0\n1\n0\n1\n') == 'Yes\n'
    assert solve('1 1\n1\n1\n') == 'Yes\n'
    assert solve('10 10\n1 1 1 0 1 1 0 0 0 1\n1 1 1 1 0 0 0 0 0 1\n0 1 0 0 0 0 0 0 1 0\n0 0 0 0 0 1 0 0 0 0\n0 1 1 1 0 1 1 1 0 0\n0 0 0 1 1 1 0 1 0 0\n0 0 0 0 1 1 0 0 1 1\n0 0 0 1 1 0 1 1 1 1\n1 1 0 1 1 0 1 1 0 0\n1 0 0 0 0 0 0 0 1 0\n0 1 0 1 0 1 1 1 0 0\n0 1 1 0 0 0 0 0 0 1\n0 1 0 0 0 1 0 0 0 0\n0 1 0 0 1 1 1 0 0 1\n0 1 1 0 1 0 1 1 0 1\n0 0 1 1 0 0 0 0 1 0\n0 0 1 0 1 0 0 0 1 1\n1 1 1 1 1 0 0 0 1 0\n0 1 1 0 0 1 0 1 0 1\n1 1 0 0 0 0 1 0 1 0\n') == 'No\n'
    assert solve('5 10\n1 1 1 0 1 1 1 1 0 0\n0 0 1 1 0 0 1 1 1 1\n0 1 1 0 0 1 1 1 1 1\n1 0 1 0 0 0 1 1 1 1\n1 0 0 0 0 0 0 0 1 0\n0 0 0 1 0 0 0 0 1 1\n0 0 0 0 1 0 1 1 1 1\n0 0 1 1 1 1 1 1 1 0\n1 0 1 0 1 0 0 0 0 0\n0 1 0 1 0 1 0 0 1 1\n') == 'No\n'
    assert solve('1 2\n0 1\n0 1\n') == 'Yes\n'
    assert solve('2 2\n0 0\n1 0\n0 0\n1 0\n') == 'Yes\n'
    assert solve('2 2\n0 1\n0 1\n0 1\n0 1\n') == 'Yes\n'
    assert solve('2 1\n1\n1\n0\n0\n') == 'No\n'
    assert solve('3 1\n0\n1\n0\n0\n1\n0\n') == 'Yes\n'
    assert solve('2 2\n0 1\n1 0\n0 1\n1 0\n') == 'Yes\n'
    assert solve('1 3\n1 1 1\n1 1 1\n') == 'Yes\n'
    assert solve('1 1\n1\n0\n') == 'No\n'
    assert solve('2 2\n0 0\n0 0\n0 1\n1 0\n') == 'No\n'
    assert solve('10 4\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n1 1 0 0\n1 1 0 0\n1 1 0 0\n1 1 0 0\n1 1 0 0\n1 1 0 0\n1 1 0 0\n1 1 0 0\n1 1 1 0\n1 1 1 0\n') == 'No\n'
    assert solve('4 10\n0 0 0 0 0 0 0 0 1 1\n0 0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0 0\n') == 'No\n'
    assert solve('1 1\n0\n1\n') == 'No\n'
    assert solve('2 4\n0 0 1 1\n0 0 0 0\n0 0 0 0\n0 0 0 0\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
