import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n-1 0 0\n0 -1 1\n0 2 -1\n') == '2\n1 3 '
    assert solve('4\n-1 3 3 3\n3 -1 3 3\n3 3 -1 3\n3 3 3 -1\n') == '0\n'
    assert solve('1\n-1\n') == '1\n1 '
    assert solve('2\n-1 0\n0 -1\n') == '2\n1 2 '
    assert solve('2\n-1 1\n2 -1\n') == '1\n2 '
    assert solve('2\n-1 2\n1 -1\n') == '1\n1 '
    assert solve('2\n-1 3\n3 -1\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
