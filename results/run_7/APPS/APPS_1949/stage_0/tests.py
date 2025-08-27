import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 5\n1 2 3\n') == '1\n1\n1\n0\n0\n'
    assert solve('4 2\n10 3 5 3\n') == '3\n2\n'
    assert solve('7 5\n5 8 10 3 6 10 8\n') == '3\n2\n1\n2\n2\n'
    assert solve('10 20\n9 10 9 10 10 9 3 10 9 3\n') == '3\n6\n1\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n'
    assert solve('50 30\n26 87 83 27 2 51 94 38 21 9 6 7 85 20 68 56 30 55 62 51 16 82 100 28 93 70 33 52 50 87 55 36 93 84 63 94 96 2 42 84 37 54 34 76 38 86 14 21 6 4\n') == '2\n2\n2\n1\n2\n5\n2\n4\n1\n5\n1\n1\n2\n3\n1\n2\n1\n1\n4\n8\n1\n1\n2\n1\n1\n6\n1\n5\n2\n6\n'
    assert solve('3 10\n5 10 5\n') == '5\n5\n0\n0\n0\n0\n0\n0\n0\n0\n'
    assert solve('1 2\n1000000000\n') == '1000000000\n0\n'
    assert solve('3 1\n3 5 10\n') == '3\n'
    assert solve('2 5\n2 3\n') == '2\n1\n0\n0\n0\n'
    print('OK')

if __name__ == '__main__':
    main()
