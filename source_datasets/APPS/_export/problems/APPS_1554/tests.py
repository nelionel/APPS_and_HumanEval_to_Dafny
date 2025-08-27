import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 2 3 4 1\n') == '1\n1 5\n'
    assert solve('5\n1 2 3 4 5\n') == '-1\n'
    assert solve('7\n1 2 1 3 1 2 1\n') == '2\n1 3\n4 7\n'
    assert solve('9\n1 2 1 2 1 2 1 2 1\n') == '3\n1 3\n4 6\n7 9\n'
    assert solve('11\n1 1 2 1 2 1 2 1 2 1 1\n') == '4\n1 2\n3 5\n6 8\n9 11\n'
    assert solve('1\n576560149\n') == '-1\n'
    assert solve('10\n460626451 460626451 460626451 460626451 460626451 460626451 460626451 460626451 460626451 460626451\n') == '5\n1 2\n3 4\n5 6\n7 8\n9 10\n'
    assert solve('10\n933677171 80672280 80672280 933677171 933677171 933677171 933677171 80672280 80672280 933677171\n') == '4\n1 3\n4 5\n6 7\n8 10\n'
    assert solve('10\n522312461 21923894 21923894 544064902 488228616 329635457 522312461 488228616 654502493 598654597\n') == '2\n1 3\n4 10\n'
    assert solve('7\n13 9 19 13 3 13 12\n') == '1\n1 7\n'
    assert solve('3\n1 1 1\n') == '1\n1 3\n'
    assert solve('5\n1 2 2 2 3\n') == '1\n1 5\n'
    assert solve('5\n1 2 2 2 1\n') == '1\n1 5\n'
    assert solve('13\n1 1 1 1 1 1 1 1 1 1 1 1 1\n') == '6\n1 2\n3 4\n5 6\n7 8\n9 10\n11 13\n'
    assert solve('4\n1 2 1 2\n') == '1\n1 4\n'
    print('OK')

if __name__ == '__main__':
    main()
