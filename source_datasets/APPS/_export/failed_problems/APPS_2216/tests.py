import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3 3\n') == '3 1 1 1 2 1 3\n3 2 1 2 2 2 3\n3 3 1 3 2 3 3\n'
    assert solve('2 3 1\n') == '6 1 1 1 2 1 3 2 3 2 2 2 1\n'
    assert solve('2 3 1\n') == '6 1 1 1 2 1 3 2 3 2 2 2 1\n'
    assert solve('2 2 2\n') == '2 1 1 1 2\n2 2 2 2 1\n'
    assert solve('2 3 3\n') == '2 1 1 1 2\n2 1 3 2 3\n2 2 2 2 1\n'
    assert solve('3 3 4\n') == '2 1 1 1 2\n2 1 3 2 3\n2 2 2 2 1\n3 3 1 3 2 3 3\n'
    assert solve('5 5 12\n') == '2 1 1 1 2\n2 1 3 1 4\n2 1 5 2 5\n2 2 4 2 3\n2 2 2 2 1\n2 3 1 3 2\n2 3 3 3 4\n2 3 5 4 5\n2 4 4 4 3\n2 4 2 4 1\n2 5 1 5 2\n3 5 3 5 4 5 5\n'
    assert solve('7 5 17\n') == '2 1 1 1 2\n2 1 3 1 4\n2 1 5 2 5\n2 2 4 2 3\n2 2 2 2 1\n2 3 1 3 2\n2 3 3 3 4\n2 3 5 4 5\n2 4 4 4 3\n2 4 2 4 1\n2 5 1 5 2\n2 5 3 5 4\n2 5 5 6 5\n2 6 4 6 3\n2 6 2 6 1\n2 7 1 7 2\n3 7 3 7 4 7 5\n'
    assert solve('2 15 3\n') == '2 1 1 1 2\n2 1 3 1 4\n26 1 5 1 6 1 7 1 8 1 9 1 10 1 11 1 12 1 13 1 14 1 15 2 15 2 14 2 13 2 12 2 11 2 10 2 9 2 8 2 7 2 6 2 5 2 4 2 3 2 2 2 1\n'
    assert solve('5 5 3\n') == '2 1 1 1 2\n2 1 3 1 4\n21 1 5 2 5 2 4 2 3 2 2 2 1 3 1 3 2 3 3 3 4 3 5 4 5 4 4 4 3 4 2 4 1 5 1 5 2 5 3 5 4 5 5\n'
    assert solve('2 4 3\n') == '2 1 1 1 2\n2 1 3 1 4\n4 2 4 2 3 2 2 2 1\n'
    print('OK')

if __name__ == '__main__':
    main()
