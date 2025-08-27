import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n3 1 5 2 6\n') == '11\n'
    assert solve('5\n1 2 3 4 5\n') == '6\n'
    assert solve('5\n1 100 101 100 1\n') == '102\n'
    assert solve('10\n96 66 8 18 30 48 34 11 37 42\n') == '299\n'
    assert solve('1\n87\n') == '0\n'
    assert solve('2\n93 51\n') == '0\n'
    assert solve('3\n31 19 5\n') == '5\n'
    assert solve('4\n86 21 58 60\n') == '118\n'
    assert solve('5\n21 6 54 69 32\n') == '74\n'
    assert solve('6\n46 30 38 9 65 23\n') == '145\n'
    assert solve('7\n82 60 92 4 2 13 15\n') == '129\n'
    assert solve('8\n77 84 26 34 17 56 76 3\n') == '279\n'
    assert solve('9\n72 49 39 50 68 35 75 94 56\n') == '435\n'
    assert solve('10\n4 2 2 4 1 2 2 4 2 1\n') == '21\n'
    assert solve('1\n4\n') == '0\n'
    assert solve('2\n3 1\n') == '0\n'
    assert solve('3\n1 2 1\n') == '1\n'
    assert solve('4\n2 3 1 2\n') == '4\n'
    assert solve('5\n2 6 2 1 2\n') == '6\n'
    assert solve('6\n1 7 3 1 6 2\n') == '12\n'
    print('OK')

if __name__ == '__main__':
    main()
