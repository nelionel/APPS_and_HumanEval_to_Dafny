import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2 2\n2 4\n6 8\n') == '4\n'
    assert solve('1 2 7\n6 7\n') == '-1\n'
    assert solve('3 2 1\n5 7\n1 2\n5 100\n') == '104\n'
    assert solve('3 3 3\n5 8 5\n11 11 17\n14 5 2\n') == '12\n'
    assert solve('3 3 3\n5 8 5\n11 11 17\n14 5 3\n') == '-1\n'
    assert solve('2 2 4\n5 5\n5 5\n') == '0\n'
    assert solve('7 4 5\n7 7 7 12\n7 12 12 7\n7 7 7 7\n7 7 12 7\n7 7 12 12\n12 12 7 12\n7 7 7 7\n') == '9\n'
    assert solve('7 7 47\n91 91 91 91 91 91 91\n91 91 91 91 91 91 91\n91 91 91 91 91 91 91\n91 91 91 91 91 91 91\n91 91 91 91 91 91 91\n91 91 91 91 91 91 91\n91 91 91 91 91 91 91\n') == '0\n'
    assert solve('7 7 47\n47 47 47 47 47 47 47\n47 47 47 47 77 47 47\n47 47 47 47 47 47 47\n47 47 47 47 47 47 47\n47 47 47 47 47 47 47\n47 47 47 47 47 47 47\n47 47 47 47 47 127 47\n') == '-1\n'
    assert solve('7 5 47\n9583 1734 4601 5353 2110\n3802 5165 7985 6293 324\n7045 653 9160 7891 4930\n1781 3520 4178 2298 3943\n1405 2956 5447 5494 6528\n3097 1640 7750 4883 8032\n4225 8455 1875 4789 4366\n') == '1508\n'
    assert solve('1 1 1\n1\n') == '0\n'
    assert solve('1 1 8\n12\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
