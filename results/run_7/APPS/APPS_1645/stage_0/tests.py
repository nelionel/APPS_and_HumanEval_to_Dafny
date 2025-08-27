import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 2 -3\n') == '5\n'
    assert solve('3\n41 -41 41\n') == '3\n'
    assert solve('1\n-1\n') == '1\n'
    assert solve('1\n0\n') == '0\n'
    assert solve('1\n1\n') == '1\n'
    assert solve('2\n-1 -1\n') == '3\n'
    assert solve('2\n-1 0\n') == '1\n'
    assert solve('2\n-1 1\n') == '2\n'
    assert solve('2\n0 -1\n') == '1\n'
    assert solve('2\n0 0\n') == '0\n'
    assert solve('2\n0 1\n') == '1\n'
    assert solve('2\n1 -1\n') == '2\n'
    assert solve('2\n1 0\n') == '1\n'
    assert solve('2\n1 1\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
