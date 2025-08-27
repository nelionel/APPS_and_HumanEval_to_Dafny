import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('0 0\n1 0\n0 1\n') == '3\n1 -1\n-1 1\n1 1\n'
    assert solve('0 -1\n-1 0\n1 1\n') == '3\n-2 -2\n2 0\n0 2\n'
    assert solve('-1 -1\n0 1\n1 1\n') == '3\n-2 -1\n0 -1\n2 3\n'
    assert solve('1000 1000\n-1000 -1000\n-1000 1000\n') == '3\n1000 -1000\n1000 3000\n-3000 -1000\n'
    assert solve('-1000 1000\n1000 -1000\n-1000 -1000\n') == '3\n1000 1000\n-3000 1000\n1000 -3000\n'
    assert solve('-4 -5\n7 10\n3 -10\n') == '3\n0 15\n-8 -25\n14 5\n'
    assert solve('-86 25\n-55 18\n58 24\n') == '3\n-199 19\n27 31\n89 17\n'
    assert solve('-301 -397\n192 317\n-98 729\n') == '3\n-11 -809\n-591 15\n395 1443\n'
    assert solve('1000 1000\n999 1000\n-1000 -1000\n') == '3\n2999 3000\n-999 -1000\n-1001 -1000\n'
    assert solve('-1000 0\n999 0\n1000 1\n') == '3\n-1001 -1\n-999 1\n2999 1\n'
    assert solve('-1000 1000\n1000 -1000\n0 1\n') == '3\n0 -1\n-2000 2001\n2000 -1999\n'
    assert solve('1000 -1000\n1000 1000\n-1000 0\n') == '3\n3000 0\n-1000 -2000\n-1000 2000\n'
    assert solve('-1000 -1000\n-1 -1000\n-1000 -2\n') == '3\n-1 -1998\n-1999 -2\n-1 -2\n'
    assert solve('0 -1000\n0 1000\n-1 -1000\n') == '3\n1 1000\n-1 -3000\n-1 1000\n'
    assert solve('0 -1000\n0 1000\n1 -1000\n') == '3\n-1 1000\n1 -3000\n1 1000\n'
    assert solve('9 5\n-6 6\n8 -8\n') == '3\n-5 19\n23 -9\n-7 -7\n'
    assert solve('5 0\n-7 -7\n-3 3\n') == '3\n1 -10\n9 10\n-15 -4\n'
    assert solve('1 -1\n1 7\n2 9\n') == '3\n0 -3\n2 1\n2 17\n'
    assert solve('-7 -9\n1 -10\n4 8\n') == '3\n-10 -27\n-4 9\n12 7\n'
    assert solve('10 3\n4 -9\n-8 -2\n') == '3\n22 -4\n-2 10\n-14 -14\n'
    print('OK')

if __name__ == '__main__':
    main()
