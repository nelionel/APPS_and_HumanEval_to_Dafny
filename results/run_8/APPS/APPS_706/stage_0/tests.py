import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 4 1 1\n') == '7\n'
    assert solve('3 4 2 1\n') == '25\n'
    assert solve('3 4 3 1\n') == '79\n'
    assert solve('1 1 1 1\n') == '2\n'
    assert solve('3 10 723 6\n') == '443623217\n'
    assert solve('14 81 51 82\n') == '908370438\n'
    assert solve('826504481 101791432 76 486624528\n') == '621999403\n'
    assert solve('475965351 844435993 96338 972382431\n') == '83709654\n'
    assert solve('528774798 650132512 6406119 36569714\n') == '505858307\n'
    assert solve('632656975 851906850 1 310973933\n') == '230360736\n'
    assert solve('1 1 352875518515340737 1\n') == '45212126\n'
    assert solve('978837295 606974665 846646545585165081 745145208\n') == '154788991\n'
    assert solve('277677243 142088706 8846851 253942280\n') == '221036825\n'
    assert solve('1 192783664 1000000000000000000 596438713\n') == '42838179\n'
    assert solve('1 1000000000 1000000000000000000 1\n') == '999999665\n'
    assert solve('1 1000000000 1000000000000000000 1000000000\n') == '999999657\n'
    assert solve('1 100000000 10000000000000 1000000000\n') == '48993\n'
    assert solve('1 1171281 1000000000000000000 100\n') == '57392869\n'
    assert solve('1 1000000000 100000000000000000 1000000000\n') == '899999965\n'
    assert solve('1 100000000 100000000000000000 10000\n') == '490010000\n'
    print('OK')

if __name__ == '__main__':
    main()
