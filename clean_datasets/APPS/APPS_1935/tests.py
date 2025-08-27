import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('15 5\n0 3 7 14 15\n11 11\n') == '45'
    assert solve('13 4\n0 3 7 13\n9 9\n') == '-1'
    assert solve('4 5\n0 3 1 2 4\n1 1\n') == '7'
    assert solve('4 5\n0 3 1 2 4\n2 1\n') == '5'
    assert solve('15 5\n15 3 7 0 14\n11 11\n') == '45'
    assert solve('15 5\n15 14 7 3 0\n11 11\n') == '45'
    assert solve('4 3\n0 4 2\n2 2\n') == '6'
    assert solve('100 5\n3 100 7 13 0\n99 5\n') == '191'
    assert solve('30 8\n0 1 9 10 23 24 26 30\n40 7\n') == '30'
    print('OK')

if __name__ == '__main__':
    main()
