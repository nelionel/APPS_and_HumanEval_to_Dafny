import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n1 5\n') == '0'
    assert solve('3\n1 2 5\n') == '1'
    assert solve('4\n1 2 3 4\n') == '2'
    assert solve('8\n7 8 9 4 5 6 1 2\n') == '6'
    assert solve('1\n1\n') == '0'
    assert solve('1\n100\n') == '0'
    assert solve('205\n5 5 3 3 6 2 9 3 8 9 6 6 10 8 1 5 3 3 1 2 9 9 9 3 9 10 3 9 8 3 5 6 6 4 6 9 2 9 10 9 5 6 6 7 4 2 6 3 4 1 10 1 7 2 7 7 3 2 6 5 5 2 9 3 8 8 7 6 6 4 2 2 6 2 3 5 7 2 2 10 1 4 6 9 2 3 7 2 2 7 4 4 9 10 7 5 8 6 5 3 6 10 2 7 5 6 6 8 3 3 9 4 3 5 7 9 3 2 1 1 3 2 1 9 3 1 4 4 10 2 5 5 8 1 4 8 5 3 1 10 8 6 5 8 3 5 4 5 4 4 6 7 2 8 10 8 7 6 6 9 6 7 1 10 3 2 5 10 4 4 5 4 3 4 8 5 3 8 10 3 10 9 7 2 1 8 6 4 6 5 8 10 2 6 7 4 9 4 5 1 8 7 10 3 1\n') == '174'
    assert solve('4\n1000000000 99999999 1000000000 1000000000\n') == '0'
    assert solve('3\n2 2 2\n') == '0'
    assert solve('5\n1 1 1 1 1\n') == '0'
    assert solve('3\n1 1 1\n') == '0'
    assert solve('6\n1 1 3 3 2 2\n') == '2'
    assert solve('7\n1 1 1 1 1 1 1\n') == '0'
    assert solve('4\n1 1 2 5\n') == '1'
    assert solve('3\n0 0 0\n') == '0'
    assert solve('5\n0 0 0 0 0\n') == '0'
    assert solve('5\n1 1 1 1 5\n') == '0'
    assert solve('5\n1 1 2 3 3\n') == '1'
    assert solve('3\n1 1 3\n') == '0'
    assert solve('3\n2 2 3\n') == '0'
    print('OK')

if __name__ == '__main__':
    main()
