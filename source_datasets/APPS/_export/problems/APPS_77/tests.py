import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n-2 2 -3 1\n') == '3\n'
    assert solve('3\n2 -5 -3\n') == '-1\n'
    assert solve('1\n1\n') == '1\n'
    assert solve('1\n-1\n') == '-1\n'
    assert solve('15\n-6004 4882 9052 413 6056 4306 9946 -4616 -6135 906 -1718 5252 -2866 9061 4046\n') == '53507\n'
    assert solve('2\n-5439 -6705\n') == '-5439\n'
    assert solve('2\n2850 6843\n') == '9693\n'
    assert solve('2\n144 9001\n') == '9145\n'
    assert solve('10\n7535 -819 2389 4933 5495 4887 -5181 -9355 7955 5757\n') == '38951\n'
    assert solve('10\n-9169 -1574 3580 -8579 -7177 -3216 7490 3470 3465 -1197\n') == '18005\n'
    assert solve('10\n941 7724 2220 -4704 -8374 -8249 7606 9502 612 -9097\n') == '28605\n'
    assert solve('10\n4836 -2331 -3456 2312 -1574 3134 -670 -204 512 -5504\n') == '8463\n'
    assert solve('10\n1184 5136 1654 3254 6576 6900 6468 327 179 7114\n') == '38613\n'
    assert solve('10\n-2152 -1776 -1810 -9046 -6090 -2324 -8716 -6103 -787 -812\n') == '-787\n'
    assert solve('3\n1 1 1\n') == '3\n'
    assert solve('5\n5 5 5 3 -1\n') == '17\n'
    assert solve('5\n-1 -2 5 3 0\n') == '7\n'
    assert solve('5\n-3 -2 5 -1 3\n') == '7\n'
    assert solve('3\n-2 2 -1\n') == '1\n'
    assert solve('5\n5 0 7 -2 3\n') == '15\n'
    print('OK')

if __name__ == '__main__':
    main()
