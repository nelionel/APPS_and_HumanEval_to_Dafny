import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n1 6 2 5 3 7\n') == '12\n'
    assert solve('6\n6 6 6 0 0 0\n') == '27\n'
    assert solve('6\n0 0 0 6 6 6\n') == '27\n'
    assert solve('6\n6 6 0 0 6 6\n') == '12\n'
    assert solve('5\n0 0 0 0 0\n') == '0\n'
    assert solve('10\n0 100 0 100 0 100 0 100 0 100\n') == '250\n'
    assert solve('1\n0\n') == '0\n'
    assert solve('2\n0 0\n') == '0\n'
    assert solve('3\n0 0 0\n') == '0\n'
    assert solve('4\n0 0 0 0\n') == '0\n'
    assert solve('2\n921 29111\n') == '14095\n'
    assert solve('2\n0 1000000000\n') == '500000000\n'
    assert solve('2\n291911 1\n') == '145955\n'
    assert solve('2\n20180000 0\n') == '10090000\n'
    assert solve('10\n10 9 7 13 7 5 13 15 10 11\n') == '27\n'
    assert solve('100\n6 3 4 5 3 4 2 4 1 2 4 1 8 5 2 2 4 4 6 8 4 10 4 4 6 8 6 5 5 4 8 4 3 3 6 5 7 2 9 7 6 5 6 3 2 6 8 10 3 6 8 7 2 3 5 4 8 6 5 6 6 8 4 1 5 6 1 8 12 5 3 3 8 2 4 2 4 5 6 6 9 5 1 2 8 8 3 7 5 3 4 5 7 6 3 9 4 6 3 6\n') == '867\n'
    assert solve('10\n1 1 1 1 1 999999999 999999999 999999999 999999999 999999999\n') == '12499999975\n'
    assert solve('10\n1 1 1 1 1 1 1 1 2 1000000000\n') == '4499999999\n'
    assert solve('14\n0 0 0 0 0 0 0 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000\n') == '24500000000\n'
    assert solve('20\n1 1 1 1 1 1 1 1 1 1 999999999 999999999 999999999 999999999 999999999 999999999 999999999 999999999 999999999 999999999\n') == '49999999900\n'
    print('OK')

if __name__ == '__main__':
    main()
