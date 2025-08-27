import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n5 -2 10 -1 4\n') == '6\n'
    assert solve('8\n5 2 5 3 -30 -30 6 9\n') == '10\n'
    assert solve('3\n-10 6 -15\n') == '0\n'
    assert solve('1\n6\n') == '0\n'
    assert solve('5\n0 5 -4 3 -1\n') == '0\n'
    assert solve('15\n1 -26 -6 26 7 10 -2 -4 -6 14 -9 25 9 -12 -28\n') == '44\n'
    assert solve('11\n3 0 1 -2 5 -5 -1 0 3 2 2\n') == '4\n'
    assert solve('7\n25 -13 17 -23 12 12 9\n') == '21\n'
    assert solve('8\n4 -10 13 -13 2 2 -11 6\n') == '2\n'
    assert solve('7\n30 -20 5 1 3 -20 30\n') == '4\n'
    assert solve('7\n5 -4 1 1 1 -4 5\n') == '2\n'
    assert solve('10\n-5 28 -18 -10 9 -2 11 -6 -19 30\n') == '7\n'
    assert solve('7\n30 -25 0 6 9 -2 10\n') == '13\n'
    assert solve('6\n8 -7 7 -6 5 5\n') == '5\n'
    assert solve('2\n1 1\n') == '1\n'
    assert solve('4\n1 1 -4 10\n') == '1\n'
    assert solve('5\n17 -16 12 -11 15\n') == '1\n'
    assert solve('7\n15 -14 10 10 10 -14 15\n') == '20\n'
    assert solve('7\n30 -29 10 10 10 -29 30\n') == '20\n'
    assert solve('4\n2 2 -3 4\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
