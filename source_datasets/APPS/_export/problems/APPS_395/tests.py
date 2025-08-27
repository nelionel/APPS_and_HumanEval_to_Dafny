import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 3 2 1 2 1\n') == 'YES\n'
    assert solve('1 1 1 1 1 99\n') == 'NO\n'
    assert solve('1000 1000 1000 1000 1000 1000\n') == 'YES\n'
    assert solve('0 0 0 0 0 0\n') == 'YES\n'
    assert solve('633 609 369 704 573 416\n') == 'NO\n'
    assert solve('353 313 327 470 597 31\n') == 'NO\n'
    assert solve('835 638 673 624 232 266\n') == 'NO\n'
    assert solve('936 342 19 398 247 874\n') == 'NO\n'
    assert solve('417 666 978 553 271 488\n') == 'NO\n'
    assert solve('71 66 124 199 67 147\n') == 'YES\n'
    assert solve('54 26 0 171 239 12\n') == 'YES\n'
    assert solve('72 8 186 92 267 69\n') == 'YES\n'
    assert solve('180 179 188 50 75 214\n') == 'YES\n'
    assert solve('16 169 110 136 404 277\n') == 'YES\n'
    assert solve('101 400 9 200 300 10\n') == 'YES\n'
    assert solve('101 400 200 9 300 10\n') == 'YES\n'
    assert solve('101 200 400 9 300 10\n') == 'YES\n'
    assert solve('101 400 200 300 9 10\n') == 'YES\n'
    assert solve('101 200 400 300 9 10\n') == 'YES\n'
    assert solve('4 4 4 4 5 4\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
