import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n18 55 16 17\n') == 'YES\n'
    assert solve('6\n40 41 43 44 44 44\n') == 'NO\n'
    assert solve('8\n5 972 3 4 1 4 970 971\n') == 'YES\n'
    assert solve('3\n959 747 656\n') == 'NO\n'
    assert solve('4\n1 2 2 3\n') == 'YES\n'
    assert solve('50\n998 30 384 289 505 340 872 223 663 31 929 625 864 699 735 589 676 399 745 635 963 381 75 97 324 612 597 797 103 382 25 894 219 458 337 572 201 355 294 275 278 311 586 573 965 704 936 237 715 543\n') == 'NO\n'
    assert solve('50\n941 877 987 982 966 979 984 810 811 909 872 980 957 897 845 995 924 905 984 914 824 840 868 910 815 808 872 858 883 952 823 835 860 874 959 972 931 867 866 987 982 837 800 921 887 910 982 980 828 869\n') == 'YES\n'
    assert solve('3\n408 410 409\n') == 'YES\n'
    assert solve('3\n903 902 904\n') == 'YES\n'
    assert solve('3\n399 400 398\n') == 'YES\n'
    assert solve('3\n450 448 449\n') == 'YES\n'
    assert solve('3\n390 389 388\n') == 'YES\n'
    assert solve('3\n438 439 440\n') == 'YES\n'
    assert solve('11\n488 688 490 94 564 615 641 170 489 517 669\n') == 'YES\n'
    assert solve('24\n102 672 983 82 720 501 81 721 982 312 207 897 159 964 611 956 118 984 37 271 596 403 772 954\n') == 'YES\n'
    assert solve('36\n175 551 70 479 875 480 979 32 465 402 640 116 76 687 874 678 359 785 753 401 978 629 162 963 886 641 39 845 132 930 2 372 478 947 407 318\n') == 'YES\n'
    assert solve('6\n10 79 306 334 304 305\n') == 'YES\n'
    assert solve('34\n787 62 26 683 486 364 684 891 846 801 969 837 359 800 836 359 471 637 732 91 841 836 7 799 959 405 416 841 737 803 615 483 323 365\n') == 'YES\n'
    assert solve('30\n860 238 14 543 669 100 428 789 576 484 754 274 849 850 586 377 711 386 510 408 520 693 23 477 266 851 728 711 964 73\n') == 'YES\n'
    assert solve('11\n325 325 324 324 324 325 325 324 324 324 324\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
