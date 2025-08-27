import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 1 2\n3 1\n4\n2 5\n') == '1\n'
    assert solve('3 2 1\n3 2 1\n5 4\n6\n') == '0\n'
    assert solve('2 1 3\n5 6\n4\n1 2 3\n') == '3\n'
    assert solve('1 5 1\n6\n5 1 2 4 7\n3\n') == '2\n'
    assert solve('11 7 9\n4 8 9 12 14 16 19 21 22 23 27\n1 2 3 11 17 18 26\n5 6 7 10 13 15 20 24 25\n') == '15\n'
    assert solve('5 10 6\n14 3 6 12 21\n7 1 5 8 10 11 13 17 18 20\n9 2 4 15 16 19\n') == '11\n'
    assert solve('1 1 1\n3\n1\n2\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
