import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n7 11\n4 7\n') == '1\n'
    assert solve('5\n1 2\n2 3\n3 4\n4 5\n5 6\n') == '3\n'
    assert solve('6\n4 8\n1 5\n4 7\n2 5\n1 3\n6 8\n') == '2\n'
    assert solve('1\n1 1\n') == '1\n'
    assert solve('2\n4 6\n4 8\n') == '1\n'
    assert solve('3\n22 22\n14 21\n9 25\n') == '2\n'
    assert solve('4\n20 59\n30 62\n29 45\n29 32\n') == '1\n'
    assert solve('5\n40 124\n40 117\n67 106\n36 121\n38 102\n') == '1\n'
    assert solve('6\n124 155\n50 93\n45 120\n54 171\n46 190\n76 179\n') == '2\n'
    assert solve('7\n94 113\n54 248\n64 325\n280 306\n62 328\n49 341\n90 324\n') == '2\n'
    assert solve('8\n116 416\n104 472\n84 476\n100 486\n199 329\n169 444\n171 487\n134 441\n') == '1\n'
    assert solve('9\n90 667\n366 539\n155 462\n266 458\n323 574\n101 298\n90 135\n641 661\n122 472\n') == '3\n'
    assert solve('10\n195 443\n229 602\n200 948\n229 876\n228 904\n296 656\n189 818\n611 626\n215 714\n403 937\n') == '2\n'
    assert solve('1\n28 74\n') == '1\n'
    assert solve('2\n28 92\n2 59\n') == '1\n'
    assert solve('3\n5 92\n1 100\n39 91\n') == '1\n'
    assert solve('4\n4 92\n29 43\n13 73\n10 79\n') == '1\n'
    assert solve('5\n64 86\n61 61\n46 54\n83 94\n19 46\n') == '3\n'
    assert solve('6\n80 84\n21 24\n44 80\n14 53\n5 10\n61 74\n') == '4\n'
    assert solve('7\n32 92\n32 86\n13 25\n45 75\n16 65\n1 99\n17 98\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
