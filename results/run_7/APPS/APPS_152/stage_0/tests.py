import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('20 3 2\n10 99\n2 4 3\n20 10 40\n4 15\n10 80\n') == '20\n'
    assert solve('20 3 2\n10 99\n2 4 3\n200 100 400\n4 15\n100 800\n') == '200\n'
    assert solve('10 3 3\n10 33\n1 7 6\n17 25 68\n2 9 10\n78 89 125\n') == '10\n'
    assert solve('94 1 1\n26 324\n7\n236\n77\n5\n') == '119\n'
    assert solve('3 4 5\n5 9\n1 2 1 1\n3 5 4 1\n1 1 1 1 3\n1 2 3 4 5\n') == '0\n'
    assert solve('1 4 2\n3 10\n2 1 1 1\n1 5 3 5\n1 1\n1 5\n') == '0\n'
    assert solve('5 3 3\n4 4\n2 3 1\n1 3 1\n1 2 2\n2 2 5\n') == '3\n'
    assert solve('4 3 2\n2 7\n1 1 1\n2 4 1\n1 4\n1 5\n') == '0\n'
    assert solve('2000000000 1 1\n2000000000 1999999999\n1\n2000000000\n1\n2000000000\n') == '4000000000000000000\n'
    assert solve('3 1 1\n2 1\n1\n1\n1\n1\n') == '3\n'
    assert solve('379 5 8\n758 10000\n512 512 512 512 512\n500 500 500 500 500\n123 123 123 123 123 123 123 123\n500 500 500 500 500 500 500 500\n') == '131072\n'
    assert solve('256 22 22\n45 42\n21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42\n21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42\n21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42\n21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42\n') == '4935\n'
    assert solve('20 3 2\n1000 99\n1 2 3\n100 200 300\n1 2\n3 4\n') == '18000\n'
    assert solve('20 3 2\n10 99\n2 4 3\n200 100 400\n4 15\n10 80\n') == '50\n'
    assert solve('2000000000 1 1\n2000000000 1\n1\n100\n1\n100\n') == '4000000000000000000\n'
    assert solve('100 1 1\n100 1\n1\n1000\n100\n1\n') == '0\n'
    assert solve('100 1 1\n100 1\n1\n1000\n99\n1\n') == '100\n'
    assert solve('2 1 1\n10 10\n2\n11\n1\n2\n') == '10\n'
    assert solve('2000000000 3 2\n1000000000 99\n2 4 3\n100 100 100\n4 15\n100 100\n') == '2000000000000000000\n'
    assert solve('2000000000 1 1\n2000000000 1\n2\n2\n2\n2\n') == '4000000000000000000\n'
    print('OK')

if __name__ == '__main__':
    main()
