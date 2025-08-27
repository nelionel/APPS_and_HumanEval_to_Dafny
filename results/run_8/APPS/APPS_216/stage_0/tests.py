import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 -2 0\n') == '3\n'
    assert solve('6\n16 23 16 15 42 8\n') == '120\n'
    assert solve('1\n-1\n') == '1\n'
    assert solve('100\n-100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100 -100\n') == '10000\n'
    assert solve('2\n-1 5\n') == '6\n'
    assert solve('3\n-2 0 1\n') == '3\n'
    assert solve('12\n-1 -2 -3 4 4 -6 -6 56 3 3 -3 3\n') == '94\n'
    assert solve('4\n1 -1 1 -1\n') == '4\n'
    assert solve('4\n100 -100 100 -100\n') == '400\n'
    assert solve('3\n-2 -5 10\n') == '17\n'
    assert solve('5\n1 -2 3 -4 5\n') == '15\n'
    assert solve('3\n-100 100 -100\n') == '300\n'
    assert solve('6\n1 -1 1 -1 1 -1\n') == '6\n'
    assert solve('6\n2 -2 2 -2 2 -2\n') == '12\n'
    assert solve('9\n12 93 -2 0 0 0 3 -3 -9\n') == '122\n'
    assert solve('6\n-1 2 4 -5 -3 55\n') == '70\n'
    assert solve('6\n-12 8 68 -53 1 -15\n') == '157\n'
    assert solve('2\n-2 1\n') == '3\n'
    assert solve('3\n100 -100 100\n') == '300\n'
    assert solve('5\n100 100 -1 -100 2\n') == '303\n'
    print('OK')

if __name__ == '__main__':
    main()
