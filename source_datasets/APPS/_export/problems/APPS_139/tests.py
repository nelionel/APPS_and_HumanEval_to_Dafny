import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 4\n1 2\n2 3\n3 2\n3 1\n') == 'YES\n'
    assert solve('5 6\n1 2\n2 3\n3 2\n3 1\n2 1\n4 5\n') == 'NO\n'
    assert solve('2 2\n1 2\n2 1\n') == 'YES\n'
    assert solve('7 7\n1 3\n3 6\n3 7\n5 3\n6 2\n6 7\n7 2\n') == 'YES\n'
    assert solve('500 50\n396 340\n47 341\n422 140\n492 209\n263 248\n461 300\n124 495\n33 6\n93 384\n389 182\n130 297\n217 329\n131 136\n355 94\n388 275\n115 368\n279 462\n126 285\n185 287\n223 221\n207 167\n203 127\n39 245\n394 444\n166 99\n399 328\n3 276\n142 325\n284 153\n65 3\n102 5\n459 168\n156 17\n99 162\n293 194\n493 198\n171 356\n269 155\n479 37\n269 336\n28 183\n363 43\n398 45\n142 68\n437 301\n150 353\n1 211\n326 340\n459 14\n90 441\n') == 'YES\n'
    assert solve('4 5\n1 3\n3 2\n2 1\n3 4\n4 1\n') == 'YES\n'
    assert solve('5 6\n1 3\n2 1\n3 5\n4 3\n5 4\n3 2\n') == 'NO\n'
    assert solve('3 4\n1 2\n2 1\n1 3\n3 1\n') == 'NO\n'
    assert solve('5 7\n1 2\n2 3\n3 1\n3 4\n4 1\n4 5\n5 1\n') == 'YES\n'
    assert solve('4 6\n1 2\n2 3\n3 1\n3 2\n3 4\n4 2\n') == 'YES\n'
    assert solve('4 5\n1 2\n2 3\n3 4\n4 1\n3 1\n') == 'YES\n'
    assert solve('6 6\n1 2\n2 3\n3 1\n4 5\n5 6\n6 3\n') == 'YES\n'
    assert solve('4 6\n2 3\n3 2\n3 4\n4 3\n4 2\n2 4\n') == 'NO\n'
    assert solve('4 5\n1 2\n2 3\n2 4\n3 1\n4 1\n') == 'YES\n'
    assert solve('4 5\n1 2\n2 1\n3 4\n4 3\n1 3\n') == 'NO\n'
    assert solve('7 6\n2 3\n3 4\n4 2\n5 6\n6 7\n7 5\n') == 'NO\n'
    assert solve('5 6\n1 2\n2 3\n3 4\n4 5\n5 1\n4 2\n') == 'YES\n'
    assert solve('4 4\n1 2\n2 1\n3 4\n4 3\n') == 'NO\n'
    assert solve('7 9\n1 2\n2 3\n1 3\n3 4\n3 5\n5 6\n6 1\n6 7\n7 1\n') == 'YES\n'
    assert solve('8 7\n1 2\n2 3\n3 4\n4 1\n4 5\n5 6\n6 3\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
