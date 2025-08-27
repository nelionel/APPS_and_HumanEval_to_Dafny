import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 4\n2 4 5 2 4\n5 3 4 6\n') == '3\n'
    assert solve('5 2\n20 40 50 20 40\n19 20\n') == '0\n'
    assert solve('6 4\n4 8 15 16 23 42\n1000 1000 1000 1000\n') == '4\n'
    assert solve('5 1\n1 1 1 1 1\n5\n') == '1\n'
    assert solve('5 1\n10 1 1 1 1\n1000\n') == '1\n'
    assert solve('5 1\n100 100 100 100 100\n100\n') == '1\n'
    assert solve('2 1\n2 1\n1\n') == '1\n'
    assert solve('2 3\n3 1\n2 4 2\n') == '1\n'
    assert solve('1 5\n4\n1 4 3 3 2\n') == '0\n'
    assert solve('5 3\n4 2 3 1 1\n2 1 3\n') == '3\n'
    assert solve('3 5\n5 2 5\n1 4 1 4 2\n') == '0\n'
    assert solve('7 3\n9 7 10 2 1 1 1\n8 9 6\n') == '3\n'
    assert solve('5 3\n2 5 3 3 2\n2 5 3\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
