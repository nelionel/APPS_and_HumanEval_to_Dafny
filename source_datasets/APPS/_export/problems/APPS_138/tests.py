import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1 3 4\n') == '3\n'
    assert solve('6 2 1 1\n') == '1\n'
    assert solve('4 4 4 4\n') == '0\n'
    assert solve('999999999 1000000000 1000000000 1000000000\n') == '1000000000\n'
    assert solve('1016 3 2 1\n') == '0\n'
    assert solve('17 100 100 1\n') == '1\n'
    assert solve('17 2 3 100\n') == '5\n'
    assert solve('18 1 3 3\n') == '2\n'
    assert solve('19 1 1 1\n') == '1\n'
    assert solve('999999997 999999990 1000000000 1000000000\n') == '1000000000\n'
    assert solve('999999998 1000000000 999999990 1000000000\n') == '999999990\n'
    assert solve('634074578 336470888 481199252 167959139\n') == '335918278\n'
    assert solve('999999999 1000000000 1000000000 999999990\n') == '1000000000\n'
    assert solve('804928248 75475634 54748096 641009859\n') == '0\n'
    assert solve('535590429 374288891 923264237 524125987\n') == '524125987\n'
    assert solve('561219907 673102149 496813081 702209411\n') == '673102149\n'
    assert solve('291882089 412106895 365329221 585325539\n') == '585325539\n'
    assert solve('757703054 5887448 643910770 58376259\n') == '11774896\n'
    assert solve('783332532 449924898 72235422 941492387\n') == '0\n'
    assert solve('513994713 43705451 940751563 824608515\n') == '131116353\n'
    print('OK')

if __name__ == '__main__':
    main()
