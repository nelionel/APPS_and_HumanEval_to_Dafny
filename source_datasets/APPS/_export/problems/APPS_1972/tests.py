import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 3 4\n2 3 0\n2 4 3\n1 4 -4\n2 1 0\n') == '4\n4\n0\n'
    assert solve('5\n1 3 4\n2 3 0\n2 4 3\n1 500000 1\n2 800 0\n') == '4\n4\n1\n'
    assert solve('2\n1 500000 1\n2 499999 1\n') == '1\n'
    assert solve('2\n1 1000 2\n2 1001 1000\n') == '2\n'
    assert solve('2\n1 500000 1\n2 500000 0\n') == '1\n'
    assert solve('2\n1 499999 1\n2 500000 499999\n') == '1\n'
    assert solve('2\n1 3213 321\n2 3213 0\n') == '321\n'
    assert solve('2\n1 500000 228\n2 250001 249999\n') == '228\n'
    assert solve('2\n1 500000 -22\n2 300000 200000\n') == '-22\n'
    print('OK')

if __name__ == '__main__':
    main()
