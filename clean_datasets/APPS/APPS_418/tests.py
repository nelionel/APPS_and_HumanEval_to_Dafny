import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\nBurunduk1 2526 2537\nBudAlNik 2084 2214\nsubscriber 2833 2749\n') == 'YES'
    assert solve('3\nApplejack 2400 2400\nFluttershy 2390 2431\nPinkie_Pie -2500 -2450\n') == 'NO'
    assert solve('1\nDb -3373 3591\n') == 'NO'
    assert solve('5\nQ2bz 960 2342\nhmX 2710 -1348\ngbAe -1969 -963\nE -160 196\npsi 2665 -3155\n') == 'NO'
    assert solve('9\nmwAz9lQ 1786 -1631\nnYgYFXZQfY -1849 -1775\nKU4jF -1773 -3376\nopR 3752 2931\nGl -1481 -1002\nR -1111 3778\n0i9B21DC 3650 289\nQ8L2dS0 358 -3305\ng -2662 3968\n') == 'NO'
    assert solve('5\nzMSBcOUf -2883 -2238\nYN -3314 -1480\nfHpuccQn06 -1433 -589\naM1NVEPQi 399 3462\n_L 2516 -3290\n') == 'NO'
    assert solve('1\na 2400 2401\n') == 'YES'
    assert solve('1\nfucker 4000 4000\n') == 'NO'
    assert solve('1\nJora 2400 2401\n') == 'YES'
    assert solve('1\nACA 2400 2420\n') == 'YES'
    assert solve('1\nAca 2400 2420\n') == 'YES'
    assert solve('1\nSub_d 2401 2402\n') == 'YES'
    assert solve('2\nHack 2400 2401\nDum 1243 555\n') == 'YES'
    assert solve('1\nXXX 2400 2500\n') == 'YES'
    assert solve('1\nfucker 2400 2401\n') == 'YES'
    assert solve('1\nX 2400 2500\n') == 'YES'
    assert solve('1\nvineet 2400 2401\n') == 'YES'
    assert solve('1\nabc 2400 2500\n') == 'YES'
    assert solve('1\naaaaa 2400 2401\n') == 'YES'
    assert solve('1\nhoge 2400 2401\n') == 'YES'
    print('OK')

if __name__ == '__main__':
    main()
