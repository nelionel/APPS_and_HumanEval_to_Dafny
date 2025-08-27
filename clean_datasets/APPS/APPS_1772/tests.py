import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n2 3 4 2 7\n') == '2\n'
    assert solve('6\n2 2 6 8 6 12\n') == '0\n'
    assert solve('3\n11 4 10\n') == '1\n'
    assert solve('1\n1\n') == '0\n'
    assert solve('1\n2\n') == '0\n'
    assert solve('1\n999999\n') == '0\n'
    assert solve('1\n1000000\n') == '0\n'
    assert solve('4\n943543 151729 379602 589828\n') == '2\n'
    assert solve('2\n468463 62253\n') == '0\n'
    assert solve('3\n352987 849349 967007\n') == '1\n'
    assert solve('20\n274039 899325 798709 157662 963297 276599 529230 80095 252956 980560 358150 82383 29856 901568 123794 275349 512273 508369 120076 170206\n') == '10\n'
    assert solve('25\n742168 377547 485672 437223 96307 902863 759104 747933 512899 410317 588598 666688 823202 257684 520631 910066 168864 71499 899972 565350 764848 754913 929040 864132 289976\n') == '10\n'
    print('OK')

if __name__ == '__main__':
    main()
