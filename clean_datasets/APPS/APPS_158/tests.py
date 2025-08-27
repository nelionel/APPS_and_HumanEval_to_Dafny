import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n1 3 2 4\n') == 'YES\n'
    assert solve('1\n3 3\n') == 'NO\n'
    assert solve('5\n1 1 1 1 2 2 3 3 3 3\n') == 'NO\n'
    assert solve('5\n1 1 1 1 1 2 2 2 2 2\n') == 'YES\n'
    assert solve('10\n1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000\n') == 'NO\n'
    assert solve('1\n2 3\n') == 'YES\n'
    assert solve('100\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1\n') == 'NO\n'
    assert solve('35\n919 240 231 858 456 891 959 965 758 30 431 73 505 694 874 543 975 445 16 147 904 690 940 278 562 127 724 314 30 233 389 442 353 652 581 383 340 445 487 283 85 845 578 946 228 557 906 572 919 388 686 181 958 955 736 438 991 170 632 593 475 264 178 344 159 414 739 590 348 884\n') == 'YES\n'
    assert solve('5\n1 2 3 4 10 10 6 7 8 9\n') == 'YES\n'
    assert solve('2\n1 1 1 2\n') == 'NO\n'
    assert solve('2\n10 4 4 4\n') == 'NO\n'
    assert solve('2\n2 3 3 3\n') == 'NO\n'
    assert solve('4\n1 2 3 4 5 4 6 7\n') == 'NO\n'
    assert solve('4\n2 5 4 5 8 3 1 5\n') == 'YES\n'
    assert solve('4\n8 2 2 4 1 4 10 9\n') == 'NO\n'
    assert solve('2\n3 8 10 2\n') == 'YES\n'
    assert solve('3\n1 3 4 4 5 6\n') == 'NO\n'
    assert solve('2\n3 3 3 4\n') == 'NO\n'
    assert solve('2\n1 1 2 2\n') == 'YES\n'
    assert solve('2\n1 1 3 3\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
