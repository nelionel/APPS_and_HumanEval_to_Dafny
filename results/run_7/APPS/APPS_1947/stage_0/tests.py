import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 7 3\n1 2 3 4\n0\n1 2 3\n0\n1 1 3\n0\n1 3 1\n0\n') == '1\n2\n2\n1\n'
    assert solve('1 3 1\n1\n0\n1 1 1\n0\n') == '0\n1\n'
    assert solve('10 15 10\n12 6 4 7 5 11 15 9 20 10\n0\n1 4 3\n0\n1 4 1\n0\n1 10 2\n0\n1 8 2\n0\n1 3 9\n0\n1 2 10\n0\n1 5 2\n0\n') == '3\n3\n4\n4\n3\n3\n2\n2\n'
    assert solve('10 1 5\n6 7 2 5 3 8 10 5 6 1\n0\n') == '3\n'
    assert solve('10 24 2\n1 1 1 1 1 1 1 1 1 1\n0\n1 1 1\n0\n1 1 1\n0\n1 3 2\n1 5 2\n1 7 2\n1 9 2\n0\n1 10 1\n0\n1 10 1\n0\n1 10 1\n0\n1 1 1\n0\n1 2 2\n1 4 2\n0\n1 6 2\n1 8 2\n0\n') == '0\n0\n1\n5\n5\n5\n5\n5\n3\n1\n'
    assert solve('10 30 2\n1 1 1 1 1 1 1 1 1 1\n0\n1 1 1\n1 10 1\n0\n1 1 1\n1 10 1\n0\n1 2 2\n0\n1 9 2\n0\n1 2 2\n1 9 2\n0\n1 3 2\n1 8 2\n0\n1 4 2\n1 7 2\n0\n1 5 1\n1 6 1\n1 5 1\n0\n1 6 1\n0\n1 10 2\n0\n1 1 1\n0\n') == '0\n0\n2\n2\n2\n2\n2\n2\n2\n1\n1\n1\n'
    assert solve('4 20 1000000000\n1000000000 1000000000 1000000000 1000000000\n1 1 1\n1 4 1\n0\n1 1 1000000000\n1 4 1000000000\n0\n1 1 1000000000\n1 4 1000000000\n1 1 1000000000\n1 4 1000000000\n1 1 1000000000\n1 4 1000000000\n1 1 1000000000\n1 4 1000000000\n0\n1 2 1\n0\n1 3 1\n0\n1 2 1\n') == '2\n2\n2\n2\n1\n'
    assert solve('3 1 3\n7 7 7\n0\n') == '1\n'
    assert solve('2 2 100\n50 150\n1 1 100\n0\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
