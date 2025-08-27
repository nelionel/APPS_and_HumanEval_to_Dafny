import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 1\n2 2\n3 3\n4 4\n') == '4\n'
    assert solve('4\n1 2\n2 3\n3 4\n4 1\n') == '0\n'
    assert solve('3\n2 828\n4 392\n4 903\n') == '3\n'
    assert solve('4\n2 3\n1 772\n3 870\n3 668\n') == '2\n'
    assert solve('5\n1 4\n6 6\n4 3\n3 4\n4 758\n') == '2\n'
    assert solve('6\n4 843\n2 107\n10 943\n9 649\n7 806\n6 730\n') == '6\n'
    assert solve('7\n351 955\n7 841\n102 377\n394 102\n549 440\n630 324\n624 624\n') == '6\n'
    assert solve('8\n83 978\n930 674\n542 22\n834 116\n116 271\n640 930\n659 930\n705 987\n') == '6\n'
    assert solve('9\n162 942\n637 967\n356 108\n768 53\n656 656\n575 32\n32 575\n53 53\n351 222\n') == '6\n'
    assert solve('10\n423 360\n947 538\n507 484\n31 947\n414 351\n169 901\n901 21\n592 22\n763 200\n656 485\n') == '8\n'
    assert solve('1\n1000 1000\n') == '1\n'
    assert solve('1\n500 1000\n') == '1\n'
    assert solve('11\n1 1\n2 2\n3 3\n4 4\n5 5\n6 6\n7 7\n8 8\n9 9\n10 10\n11 11\n') == '11\n'
    assert solve('2\n7 7\n5 359\n') == '2\n'
    assert solve('2\n465 706\n706 706\n') == '1\n'
    assert solve('2\n1 1\n1 1\n') == '0\n'
    assert solve('3\n1 1\n1 1\n2 2\n') == '1\n'
    assert solve('5\n1 1\n1 2\n2 3\n3 4\n4 3\n') == '1\n'
    assert solve('3\n1 2\n1 2\n1 1\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
