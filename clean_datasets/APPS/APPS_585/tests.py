import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 3\n12 10 20 20 25 30\n10 20 30\n') == '2\n'
    assert solve('4 2\n1 3 3 7\n3 7\n') == '0\n'
    assert solve('8 2\n1 2 2 2 2 2 2 2\n1 2\n') == '7\n'
    assert solve('18 10\n8 1 2 3 4 9 9 5 1 6 6 7 8 6 2 9 10 7\n1 2 3 4 5 6 7 8 9 10\n') == '0\n'
    assert solve('1 1\n1000000000\n1000000000\n') == '1\n'
    assert solve('1 1\n1\n1\n') == '1\n'
    assert solve('5 1\n7 10 3 11 3\n3\n') == '1\n'
    assert solve('5 1\n7 10 3 11 2\n3\n') == '0\n'
    assert solve('10 1\n1 1 1 1 1 1 1 1 1 1\n1\n') == '1\n'
    assert solve('2 3\n1 3\n1 2 3\n') == '0\n'
    assert solve('1 5\n1\n1 2 3 4 1000000000\n') == '0\n'
    assert solve('9 9\n3 4 5 6 7 8 9 10 11\n3 4 5 6 7 8 9 10 11\n') == '1\n'
    assert solve('3 2\n2 2 3\n1 2\n') == '0\n'
    assert solve('5 2\n2 1 2 3 2\n1 3\n') == '0\n'
    assert solve('1 1\n2\n1\n') == '0\n'
    assert solve('6 3\n12 10 20 20 15 30\n10 20 30\n') == '0\n'
    assert solve('2 2\n10 7\n5 7\n') == '0\n'
    assert solve('3 3\n2 5 6\n1 5 6\n') == '0\n'
    assert solve('1 1\n3\n2\n') == '0\n'
    assert solve('2 3\n2 3\n1 2 3\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
