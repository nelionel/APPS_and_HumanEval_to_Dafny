import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n3 10\n6 3\n8 2\n1 4\n4 10\n4 1\n3 2\n2 6\n1 100\n2 15\n10 11\n14 100\n') == '2\n3\n-1\n'
    assert solve('7\n5 1000000000\n2 1\n1 10\n1 1\n4 1000000000\n3 3\n1 1000000000\n5 1\n2 999999999\n3 1\n2 10000000\n4 10000000\n10000000 999999999\n9999900 12\n9999999 55\n9999999 1\n2 1000000\n1000000 1000000\n999999 1\n3 999999911\n3 1\n11 1000000000\n10 9\n3 1000000000\n1231 1200\n1000 800\n1 100\n') == '999999997\n250000000\n499999999\n1\n1\n499999951\n4999995\n'
    assert solve('1\n1 1\n3 1\n') == '1\n'
    assert solve('1\n2 10\n8 10\n11 14\n') == '1\n'
    assert solve('1\n1 1\n1 100\n') == '1\n'
    assert solve('1\n1 1\n10 10\n') == '1\n'
    assert solve('1\n1 10\n11 100\n') == '1\n'
    assert solve('1\n1 5\n6 7\n') == '1\n'
    assert solve('1\n1 8\n10 100\n') == '1\n'
    assert solve('1\n1 10\n10 11\n') == '1\n'
    assert solve('1\n5 10\n1 2\n2 3\n3 4\n4 5\n999 9999\n') == '1\n'
    assert solve('1\n2 100\n100 101\n1 101\n') == '1\n'
    assert solve('1\n1 10\n20 25\n') == '1\n'
    assert solve('1\n1 10\n11 12\n') == '1\n'
    assert solve('1\n1 5\n5 5\n') == '1\n'
    assert solve('1\n1 10\n20 10000\n') == '1\n'
    assert solve('1\n2 10\n10 120\n8 10\n') == '1\n'
    assert solve('1\n2 5\n10 100\n2 1\n') == '1\n'
    assert solve('1\n5 5\n1 2\n2 3\n3 4\n4 5\n5 6\n') == '1\n'
    assert solve('1\n2 1\n1 1\n1 1\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
