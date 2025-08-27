import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 2\n1 2\n1 0\n0 1\n0 2\n') == 'NO'
    assert solve('2\n1 3\n1 0\n-1 3\n') == 'YES'
    assert solve('2\n1 3\n1 0\n0 2\n') == 'YES'
    assert solve('2\n1 3\n1 0\n0 3\n') == 'NO'
    assert solve('2\n0 1\n-1000000 1000000\n1000000 -1000000\n') == 'NO'
    assert solve('2\n-1337 1888\n-1000000 1000000\n1000000 -1000000\n') == 'YES'
    assert solve('2\n-1337 1888\n-1000000 1000000\n-999999 -1000000\n') == 'NO'
    assert solve('15\n30 32\n-45 1\n-22 -81\n4 42\n-83 -19\n97 70\n55 -91\n-45 -64\n0 64\n11 96\n-16 76\n-46 52\n0 91\n31 -90\n6 75\n65 14\n') == 'NO'
    assert solve('15\n-1 3\n2 -4\n0 -6\n-2 -5\n0 -1\n-1 -2\n3 6\n4 4\n0 -4\n1 5\n5 -4\n-5 -6\n3 -6\n5 -3\n-1 6\n-3 -1\n') == 'YES'
    assert solve('5\n-197 -126\n0 -94\n-130 -100\n-84 233\n-173 -189\n61 -200\n') == 'NO'
    assert solve('2\n9 10\n-7 -11\n9 2\n') == 'NO'
    assert solve('3\n4 11\n-2 14\n2 -15\n-8 -15\n') == 'YES'
    assert solve('2\n1 2\n2 -2\n0 2\n') == 'NO'
    assert solve('10\n1 3\n1 5\n1 2\n1 4\n1 6\n1 3\n1 7\n1 -5\n1 -1\n1 1\n1 8\n') == 'NO'
    assert solve('10\n22290 75956\n-66905 -22602\n-88719 12654\n-191 -81032\n0 -26057\n-39609 0\n0 51194\n2648 88230\n90584 15544\n0 23060\n-29107 26878\n') == 'NO'
    assert solve('2\n-1337 1888\n100000 -100000\n99999 -100000\n') == 'YES'
    assert solve('2\n-100000 100000\n100000 100000\n100000 99999\n') == 'NO'
    assert solve('2\n-100000 100000\n100000 -100000\n99999 100000\n') == 'NO'
    assert solve('2\n-100000 100000\n100000 100000\n100000 99876\n') == 'NO'
    assert solve('2\n9 10\n4 -10\n-9 4\n') == 'NO'
    print('OK')

if __name__ == '__main__':
    main()
