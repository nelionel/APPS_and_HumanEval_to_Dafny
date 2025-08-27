import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 1 2 3\n') == '5\n'
    assert solve('1 3 2 3\n') == '4\n'
    assert solve('916200 69682 2 3\n') == '1832399\n'
    assert solve('808351 17767 433 509\n') == '826121\n'
    assert solve('8851 901 20897 26183\n') == '9752\n'
    assert solve('5099 2895 16273 29473\n') == '7994\n'
    assert solve('5099 2895 16273 29473\n') == '7994\n'
    assert solve('4969 694 293 2347\n') == '5663\n'
    assert solve('683651932 161878530 2 5\n') == '1367303863\n'
    assert solve('325832598 637961741 2 3\n') == '1156553206\n'
    assert solve('999999999 1 2 3\n') == '1999999997\n'
    assert solve('11006 976 6287 9007\n') == '11982\n'
    assert solve('150064728 173287472 439 503\n') == '323353664\n'
    assert solve('819712074 101394406 6173 7307\n') == '921106500\n'
    assert solve('67462086 313228052 15131 29027\n') == '380690138\n'
    assert solve('500000000 500000000 29983 29989\n') == '1000000001\n'
    assert solve('500000000 500000000 2 3\n') == '1199999999\n'
    assert solve('500000000 500000000 29959 29983\n') == '1000000001\n'
    assert solve('999999999 1 29983 29989\n') == '1000033352\n'
    assert solve('1 999999999 29983 29989\n') == '1000033345\n'
    print('OK')

if __name__ == '__main__':
    main()
