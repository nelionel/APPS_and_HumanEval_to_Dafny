import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n24 21 14 10\n') == '3\n'
    assert solve('2\n500 500\n') == '0\n'
    assert solve('3\n14 5 1\n') == '-1\n'
    assert solve('5\n1 3 6 9 12\n') == '1\n'
    assert solve('1\n1000000000\n') == '0\n'
    assert solve('2\n1000000000 1\n') == '0\n'
    assert solve('3\n34 70 52\n') == '-1\n'
    assert solve('3\n1 2 1\n') == '1\n'
    assert solve('6\n1 1 3 5 6 5\n') == '4\n'
    assert solve('3\n2 1 2\n') == '1\n'
    assert solve('10\n9 5 3 4 7 1 2 8 10 6\n') == '-1\n'
    assert solve('4\n20 15 20 15\n') == '-1\n'
    assert solve('4\n10 21 14 24\n') == '-1\n'
    assert solve('3\n5 9 5\n') == '-1\n'
    assert solve('10\n10 9 8 7 6 1 2 3 4 5\n') == '-1\n'
    assert solve('4\n2 6 3 1\n') == '-1\n'
    assert solve('5\n1 3 6 8 10\n') == '2\n'
    assert solve('4\n1 3 1 3\n') == '4\n'
    assert solve('3\n3 1 2\n') == '2\n'
    assert solve('3\n33 69 51\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
