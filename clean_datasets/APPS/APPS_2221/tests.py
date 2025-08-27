import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('0 0\n4 6\n3\nUUU\n') == '5\n'
    assert solve('0 3\n0 0\n3\nUDD\n') == '3\n'
    assert solve('0 0\n0 1\n1\nL\n') == '-1\n'
    assert solve('0 0\n0 1\n2\nLU\n') == '2\n'
    assert solve('0 0\n1000000000 1000000000\n2\nDR\n') == '2000000000\n'
    assert solve('0 1\n2 1\n1\nR\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
