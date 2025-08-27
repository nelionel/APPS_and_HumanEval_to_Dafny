import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 1 2 2\n') == 'YES'
    assert solve('6\n1 2 3 4 5 6\n') == 'NO'
    assert solve('2\n1 1\n') == 'YES'
    assert solve('2\n1 2\n') == 'NO'
    assert solve('5\n1000000000 1000000000 1000000000 1000000000 1000000000\n') == 'YES'
    assert solve('2\n641009859 641009859\n') == 'YES'
    assert solve('2\n9859 9859\n') == 'YES'
    assert solve('2\n10051 9859\n') == 'NO'
    assert solve('2\n10052 9859\n') == 'NO'
    assert solve('2\n9860 9859\n') == 'NO'
    assert solve('3\n319728747 773363571 580543238\n') == 'YES'
    assert solve('3\n10224 4237 5987\n') == 'YES'
    assert solve('3\n772674020 797853944 81685387\n') == 'NO'
    assert solve('3\n10406 5987 4237\n') == 'NO'
    assert solve('3\n10407 5987 4237\n') == 'NO'
    assert solve('3\n10225 4237 5987\n') == 'NO'
    assert solve('4\n673102149 496813081 561219907 702209411\n') == 'YES'
    assert solve('6\n7926 6259 770 7448 25457 3054\n') == 'YES'
    assert solve('5\n564718673 365329221 412106895 291882089 585325539\n') == 'NO'
    assert solve('7\n2532 23007 2387 4898 4636 5422 2988\n') == 'NO'
    print('OK')

if __name__ == '__main__':
    main()
