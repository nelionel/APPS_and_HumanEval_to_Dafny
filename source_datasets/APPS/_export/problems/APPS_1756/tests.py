import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n1 3 1\n') == '5'
    assert solve('3 6\n3 3 3\n') == '12'
    assert solve('5 6\n4 2 3 1 3\n') == '15'
    assert solve('6 1\n1 1 1 300 1 1\n') == '300'
    assert solve('3 10\n5 8 1\n') == '45'
    assert solve('1 1\n1\n') == '1'
    assert solve('4 14\n4 9 2 7\n') == '66'
    assert solve('8 20\n3 2 1 1 6 2 6 1\n') == '55'
    assert solve('10 6\n6 4 8 9 9 10 5 2 8 1\n') == '45'
    assert solve('48 14\n1 1 1 1 1 6 1 1 1 1 1 1 3 3 1 1 1 1 1 2 2 2 1 1 1 1 1 1 2 1 4 1 1 1 1 1 1 1 1 1 1 7 1 1 1 1 1 5\n') == '42'
    assert solve('18 445\n89 24 6 83 53 67 17 38 39 45 2 98 72 29 38 59 78 98\n') == '18022'
    assert solve('2 179\n444 57\n') == '63545'
    print('OK')

if __name__ == '__main__':
    main()
