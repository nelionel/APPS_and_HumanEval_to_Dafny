import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n2 0\n0 2\n') == '90.0000000000\n'
    assert solve('3\n2 0\n0 2\n-2 2\n') == '135.0000000000\n'
    assert solve('4\n2 0\n0 2\n-2 0\n0 -2\n') == '270.0000000000\n'
    assert solve('2\n2 1\n1 2\n') == '36.8698976458\n'
    assert solve('1\n1 1\n') == '0.0000000000\n'
    assert solve('10\n9 7\n10 7\n6 5\n6 10\n7 6\n5 10\n6 7\n10 9\n5 5\n5 8\n') == '28.4429286244\n'
    assert solve('10\n-1 28\n1 28\n1 25\n0 23\n-1 24\n-1 22\n1 27\n0 30\n1 22\n1 21\n') == '5.3288731964\n'
    assert solve('10\n-5 9\n-10 6\n-8 8\n-9 9\n-6 5\n-8 9\n-5 7\n-6 6\n-5 10\n-8 7\n') == '32.4711922908\n'
    assert solve('10\n6 -9\n9 -5\n10 -5\n7 -5\n8 -7\n8 -10\n8 -5\n6 -10\n7 -6\n8 -9\n') == '32.4711922908\n'
    assert solve('10\n-5 -7\n-8 -10\n-9 -5\n-5 -9\n-9 -8\n-7 -7\n-6 -8\n-6 -10\n-10 -7\n-9 -6\n') == '31.8907918018\n'
    assert solve('10\n-1 -29\n-1 -26\n1 -26\n-1 -22\n-1 -24\n-1 -21\n1 -24\n-1 -20\n-1 -23\n-1 -25\n') == '5.2483492565\n'
    assert solve('10\n21 0\n22 1\n30 0\n20 0\n28 0\n29 0\n21 -1\n30 1\n24 1\n26 0\n') == '5.3288731964\n'
    assert solve('10\n-20 0\n-22 1\n-26 0\n-22 -1\n-30 -1\n-30 0\n-28 0\n-24 1\n-23 -1\n-29 1\n') == '5.2051244050\n'
    assert solve('10\n-5 -5\n5 -5\n-4 -5\n4 -5\n1 -5\n0 -5\n3 -5\n-2 -5\n2 -5\n-3 -5\n') == '90.0000000000\n'
    assert solve('10\n-5 -5\n-4 -5\n-2 -5\n4 -5\n5 -5\n3 -5\n2 -5\n-1 -5\n-3 -5\n0 -5\n') == '90.0000000000\n'
    assert solve('10\n-1 -5\n-5 -5\n2 -5\n-2 -5\n1 -5\n5 -5\n0 -5\n3 -5\n-4 -5\n-3 -5\n') == '90.0000000000\n'
    assert solve('10\n-1 -5\n-5 -5\n-4 -5\n3 -5\n0 -5\n4 -5\n1 -5\n-2 -5\n5 -5\n-3 -5\n') == '90.0000000000\n'
    assert solve('10\n5 -5\n4 -5\n-1 -5\n1 -5\n-4 -5\n3 -5\n0 -5\n-5 -5\n-2 -5\n-3 -5\n') == '90.0000000000\n'
    assert solve('10\n2 -5\n-4 -5\n-2 -5\n4 -5\n-5 -5\n-1 -5\n0 -5\n-3 -5\n3 -5\n1 -5\n') == '83.6598082541\n'
    assert solve('5\n2 1\n0 1\n2 -1\n-2 -1\n2 0\n') == '233.1301023542\n'
    print('OK')

if __name__ == '__main__':
    main()
