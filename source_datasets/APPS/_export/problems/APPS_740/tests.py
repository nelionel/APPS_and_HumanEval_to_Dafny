import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1 1 1 5 5 5\n') == '15\n'
    assert solve('8 4 3 2 10 5 2\n') == '32\n'
    assert solve('10000 1000 1000 1000 1000 1000 1000\n') == '12000\n'
    assert solve('8 3 4 3 10 9 4\n') == '43\n'
    assert solve('5 2 4 5 9 9 6\n') == '42\n'
    assert solve('4 5 1 2 4 6 2\n') == '30\n'
    assert solve('11 5 5 1 9 6 8\n') == '103\n'
    assert solve('1 3 2 2 5 2 8\n') == '15\n'
    assert solve('2933 578 144 393 710 699 874\n') == '16263\n'
    assert solve('2460 502 99 260 659 409 586\n') == '11470\n'
    assert solve('1444 75 246 287 64 416 2\n') == '2690\n'
    assert solve('4076 135 200 961 469 286 418\n') == '15243\n'
    assert solve('7251 708 347 932 65 292 778\n') == '7169\n'
    assert solve('2587 576 790 959 526 2 194\n') == '2826\n'
    assert solve('3059 340 745 826 123 712 906\n') == '4589\n'
    assert solve('2042 913 892 853 528 719 322\n') == '3007\n'
    assert solve('7378 781 38 527 125 781 682\n') == '153102\n'
    assert solve('7850 546 993 554 882 299 98\n') == '13627\n'
    assert solve('3362 118 29 661 871 976 807\n') == '114894\n'
    assert solve('5994 691 983 688 820 982 519\n') == '9043\n'
    print('OK')

if __name__ == '__main__':
    main()
