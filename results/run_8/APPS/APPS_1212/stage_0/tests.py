import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 3\n1 2 6 1 1 7 1\n') == '3\n'
    assert solve('1 1\n100\n') == '1\n'
    assert solve('2 1\n10 20\n') == '1\n'
    assert solve('10 5\n1 2 3 1 2 2 3 1 4 5\n') == '1\n'
    assert solve('10 2\n3 1 4 1 4 6 2 1 4 6\n') == '7\n'
    assert solve('2 2\n20 10\n') == '1\n'
    assert solve('2 1\n20 1\n') == '2\n'
    assert solve('3 1\n1 2 3\n') == '1\n'
    assert solve('3 1\n2 1 3\n') == '2\n'
    assert solve('3 1\n3 2 1\n') == '3\n'
    assert solve('3 2\n1 2 3\n') == '1\n'
    assert solve('3 2\n3 2 1\n') == '2\n'
    assert solve('3 3\n1 2 3\n') == '1\n'
    assert solve('4 2\n9 8 11 7\n') == '1\n'
    assert solve('4 2\n10 1 2 3\n') == '2\n'
    assert solve('6 3\n56 56 56 2 1 2\n') == '4\n'
    assert solve('8 3\n1 1 1 1 2 60 90 1\n') == '1\n'
    assert solve('4 1\n1 5 2 2\n') == '1\n'
    assert solve('4 2\n4 6 7 4\n') == '1\n'
    assert solve('10 4\n1 1 1 4 4 4 4 4 4 3\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
