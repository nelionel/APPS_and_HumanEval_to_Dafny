import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n10 7 1 9 10 15\n') == '26\n'
    assert solve('1\n400000\n') == '400000\n'
    assert solve('7\n8 9 26 11 12 29 14\n') == '55\n'
    assert solve('10\n10 60 12 13 14 15 16 66 18 130\n') == '130\n'
    assert solve('2\n399999 400000\n') == '799999\n'
    assert solve('2\n2 1\n') == '2\n'
    assert solve('7\n2 1 4 3 4 5 8\n') == '14\n'
    assert solve('2\n1 1\n') == '1\n'
    assert solve('9\n18 11 24 7 18 10 1 20 17\n') == '24\n'
    assert solve('9\n1 3 1 2 6 3 4 5 9\n') == '12\n'
    assert solve('9\n1 3 1 2 6 2 3 4 9\n') == '10\n'
    assert solve('3\n3 6 5\n') == '8\n'
    assert solve('8\n1 2 3 4 5 7 8 9\n') == '24\n'
    assert solve('8\n1 1 2 2 3 3 4 4\n') == '7\n'
    assert solve('9\n1 1 1 5 5 5 9 9 9\n') == '15\n'
    assert solve('9\n4 10 21 7 23 9 15 11 12\n') == '44\n'
    assert solve('8\n1 1 1 1 1 3 4 5\n') == '13\n'
    assert solve('6\n1 1 1 2 3 4\n') == '10\n'
    assert solve('8\n1 1 1 1 1 2 3 4\n') == '10\n'
    assert solve('10\n1 1 1 1 1 1 1 1 1 1\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
