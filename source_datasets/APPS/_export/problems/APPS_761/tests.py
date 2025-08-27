import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n2 1 2 1\n') == '4'
    assert solve('5\n0 -1 -1 -1 -1\n') == '4'
    assert solve('2\n10 8\n') == '2'
    assert solve('5\n-14 -2 0 -19 -12\n') == '47'
    assert solve('6\n-15 2 -19 20 0 9\n') == '65'
    assert solve('3\n17 4 -1\n') == '22'
    assert solve('4\n20 3 -15 7\n') == '45'
    assert solve('1\n11\n') == '11'
    assert solve('1\n-10\n') == '-10'
    assert solve('7\n-8 9 0 -10 -20 -8 3\n') == '58'
    assert solve('9\n2 4 -4 15 1 11 15 -7 -20\n') == '79'
    assert solve('10\n-20 0 3 -5 -18 15 -3 -9 -7 9\n') == '89'
    assert solve('8\n-1 5 -19 4 -12 20 1 -12\n') == '74'
    assert solve('1\n-1000000000\n') == '-1000000000'
    assert solve('3\n-1 -2 -3\n') == '4'
    assert solve('3\n-1 -1 -1\n') == '1'
    assert solve('2\n-9 -3\n') == '6'
    assert solve('5\n-1 -1 -1 -1 -1\n') == '3'
    assert solve('2\n-1 -1\n') == '0'
    assert solve('5\n-7 -1 -1 -1 -1\n') == '9'
    print('OK')

if __name__ == '__main__':
    main()
