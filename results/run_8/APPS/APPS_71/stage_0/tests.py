import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 3 8 1 1\n') == '3 2 3'
    assert solve('4 2 9 4 2\n') == '2 1 1'
    assert solve('5 5 25 4 3\n') == '1 1 1'
    assert solve('100 100 1000000000000000000 100 100\n') == '101010101010101 50505050505051 50505050505051'
    assert solve('3 2 15 2 2\n') == '4 2 3'
    assert solve('4 1 8 3 1\n') == '3 1 2'
    assert solve('3 2 8 2 1\n') == '2 1 2'
    assert solve('4 2 9 4 1\n') == '2 1 1'
    assert solve('1 3 7 1 1\n') == '3 2 3'
    assert solve('2 2 8 2 1\n') == '2 2 2'
    assert solve('3 1 6 2 1\n') == '3 1 3'
    assert solve('5 6 30 5 4\n') == '1 1 1'
    assert solve('3 8 134010 3 4\n') == '8376 4188 4188'
    assert solve('10 10 25 5 1\n') == '1 0 0'
    assert solve('100 100 1000000000 16 32\n') == '101011 50505 101010'
    assert solve('100 100 1 23 39\n') == '1 0 0'
    assert solve('1 1 1000000000 1 1\n') == '1000000000 1000000000 1000000000'
    assert solve('1 1 1 1 1\n') == '1 1 1'
    assert solve('47 39 1772512 1 37\n') == '989 494 495'
    assert solve('37 61 421692 24 49\n') == '192 96 192'
    print('OK')

if __name__ == '__main__':
    main()
