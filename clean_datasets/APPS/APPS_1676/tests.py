import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 1\n2 9\n4 8\n10 9\n15 2\n19 1\n') == '11 19 -1 21 22 \n'
    assert solve('4 1\n2 8\n4 8\n10 9\n15 2\n') == '10 18 27 -1 \n'
    assert solve('1 1\n1000000000 1000000000\n') == '2000000000 \n'
    assert solve('4 3\n999999996 1000000000\n999999997 1000000000\n999999998 1000000000\n999999999 1000000000\n') == '1999999996 2999999996 3999999996 4999999996 \n'
    assert solve('5 1\n2 1\n3 6\n4 5\n6 4\n7 2\n') == '3 9 14 -1 -1 \n'
    assert solve('10 2\n4 14\n5 2\n6 6\n7 11\n8 6\n9 5\n10 13\n11 8\n13 2\n20 2\n') == '18 20 26 -1 -1 -1 -1 -1 -1 28 \n'
    assert solve('6 4\n2 4\n4 2\n5 2\n6 2\n7 2\n9 2\n') == '6 8 10 12 14 16 \n'
    assert solve('8 3\n1 2\n3 1\n4 3\n5 3\n6 1\n7 2\n8 8\n9 7\n') == '3 4 7 10 11 13 21 -1 \n'
    assert solve('10 3\n1 14\n3 2\n5 4\n6 9\n9 1\n12 22\n15 11\n18 8\n28 2\n29 4\n') == '15 17 21 30 -1 -1 41 49 51 -1 \n'
    assert solve('5 2\n2 7\n3 3\n7 4\n9 1\n10 2\n') == '9 12 16 17 -1 \n'
    assert solve('4 1\n2 1\n6 5\n9 2\n10 3\n') == '3 11 13 -1 \n'
    assert solve('4 1\n1 2\n2 1\n3 1\n4 3\n') == '3 4 5 8 \n'
    assert solve('6 3\n1 2\n2 3\n100 200\n200 300\n10000 20000\n20000 30000\n') == '3 6 300 600 30000 60000 \n'
    print('OK')

if __name__ == '__main__':
    main()
