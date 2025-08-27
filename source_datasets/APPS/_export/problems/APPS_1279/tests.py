import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 4\n9 14 6 2 11\n8 4 7 20\n') == '3'
    assert solve('5 1\n2 4 6 8 10\n5\n') == '1'
    assert solve('1 4\n10\n20 30 40 50\n') == '0'
    assert solve('27 9\n72 105 100 105 110 103 32 109 101 115 115 97 103 101 115 32 105 110 32 116 101 115 116 99 97 115 101\n83 110 101 97 107 32 49 48 48\n') == '9'
    assert solve('3 10\n107 117 110\n71 114 101 101 110 71 114 97 112 101\n') == '3'
    assert solve('7 4\n116 111 117 114 105 115 116\n112 101 116 114\n') == '4'
    assert solve('10 10\n522312461 931001459 598654597 488228616 544064902 21923894 329635457 980089248 988262691 654502493\n967529230 543358150 835120075 128123793 809901567 613170206 152157661 479980560 859252956 318029856\n') == '10'
    assert solve('1 10\n1\n1 2 3 4 5 6 7 8 9 10\n') == '1'
    assert solve('5 1\n1 2 3 4 5\n1\n') == '1'
    assert solve('7 4\n2 2 1 1 1 1 1\n2 2 2 1\n') == '4'
    assert solve('4 1\n1 1 1 2\n2\n') == '1'
    assert solve('4 1\n3 5 7 8\n2\n') == '1'
    assert solve('5 2\n1 2 2 2 2\n1 1\n') == '2'
    assert solve('4 2\n3 2 1 4\n2 3\n') == '2'
    assert solve('2 4\n1 2\n1 1 2 2\n') == '2'
    assert solve('4 1\n2 2 3 3\n2\n') == '1'
    assert solve('5 1\n2 2 2 3 3\n3\n') == '1'
    assert solve('4 1\n1 1 2 2\n2\n') == '1'
    assert solve('1 5\n3\n3 4 4 4 4\n') == '1'
    assert solve('6 4\n2 4 6 1 3 5\n8 10 7 9\n') == '4'
    print('OK')

if __name__ == '__main__':
    main()
