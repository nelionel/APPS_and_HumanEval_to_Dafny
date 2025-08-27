import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 1\n') == '1\n'
    assert solve('5\n1 2 2 2\n') == '3\n'
    assert solve('18\n1 1 1 4 4 3 2 2 2 10 8 9 9 9 10 10 4\n') == '4\n'
    assert solve('2\n1\n') == '2\n'
    assert solve('3\n1 2\n') == '3\n'
    assert solve('20\n1 1 1 1 1 4 1 2 4 1 2 1 7 1 2 2 9 7 1\n') == '2\n'
    assert solve('20\n1 2 1 2 2 1 2 4 1 6 2 2 4 3 2 6 2 5 9\n') == '2\n'
    assert solve('20\n1 1 1 4 2 4 3 1 2 8 3 2 11 13 15 1 12 13 12\n') == '4\n'
    assert solve('20\n1 2 2 4 3 5 5 6 6 9 11 9 9 12 13 10 15 13 15\n') == '4\n'
    assert solve('20\n1 2 3 4 5 6 7 8 9 6 11 12 12 7 13 15 16 11 13\n') == '8\n'
    assert solve('10\n1 1 1 2 1 3 4 2 1\n') == '2\n'
    assert solve('30\n1 1 1 2 1 2 1 1 2 1 1 1 2 2 4 3 6 2 3 5 3 4 11 5 3 3 4 7 6\n') == '4\n'
    assert solve('40\n1 1 1 1 1 1 1 1 1 3 4 3 3 1 3 6 7 4 5 2 4 3 9 1 4 2 5 3 5 9 5 9 10 12 3 7 2 11 1\n') == '2\n'
    assert solve('50\n1 1 1 1 1 2 3 3 2 1 1 2 3 1 3 1 5 6 4 1 1 2 1 2 1 10 17 2 2 4 12 9 6 6 5 13 1 3 2 8 25 3 22 1 10 13 6 3 2\n') == '4\n'
    assert solve('10\n1 1 1 1 2 1 3 4 3\n') == '2\n'
    assert solve('30\n1 2 1 1 1 2 1 4 2 3 9 2 3 2 1 1 4 3 12 4 8 8 3 7 9 1 9 19 1\n') == '2\n'
    assert solve('40\n1 1 1 2 3 1 2 1 3 7 1 3 4 3 2 3 4 1 2 2 4 1 7 4 1 3 2 1 4 5 3 10 14 11 10 13 8 7 4\n') == '2\n'
    assert solve('50\n1 2 1 1 1 3 1 3 1 5 3 2 7 3 6 6 3 1 4 2 3 10 8 9 1 4 5 2 8 6 12 9 7 5 7 19 3 15 10 4 12 4 19 5 16 5 3 13 5\n') == '2\n'
    assert solve('10\n1 1 1 2 3 2 1 2 3\n') == '2\n'
    assert solve('30\n1 1 1 1 2 1 4 4 2 3 2 1 1 1 1 3 1 1 3 2 3 5 1 2 9 16 2 4 3\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
