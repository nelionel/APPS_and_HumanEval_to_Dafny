import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 3\n1 5 16 18 7 2 10\nbaaaaca\n') == '54\n'
    assert solve('5 5\n2 4 1 3 1000\naaaaa\n') == '1010\n'
    assert solve('5 4\n2 4 1 3 1000\naaaaa\n') == '1009\n'
    assert solve('8 1\n10 15 2 1 4 8 15 16\nqqwweerr\n') == '41\n'
    assert solve('6 3\n14 18 9 19 2 15\ncccccc\n') == '52\n'
    assert solve('2 1\n10 10\nqq\n') == '10\n'
    assert solve('1 1\n10\nz\n') == '10\n'
    assert solve('1 1\n1\na\n') == '1\n'
    assert solve('1 1\n1000000000\nz\n') == '1000000000\n'
    assert solve('38 1\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 53 1 1 1 1 1 1 1 1 1 1 1 1 1 1\naaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n') == '53\n'
    assert solve('38 1\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 53 1 1 1 1 1 1 1 1 1 1 1 1 1\naaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n') == '53\n'
    assert solve('38 1\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 53 53 1 1 1 1 1 1 1 1 1 1 1 1\naaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n') == '53\n'
    assert solve('38 1\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 53 53 53 1 1 1 1 1 1 1 1 1 1 1\naaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n') == '53\n'
    print('OK')

if __name__ == '__main__':
    main()
