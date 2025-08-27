import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n2 3 5 7 11 13\n5\n3 4 5 5 6\n') == '10\n'
    assert solve('6\n2 3 5 7 11 13\n9\n1 2 2 3 3 4 5 5 6\n') == '16\n'
    assert solve('3\n10 200 300\n4\n1 2 2 3\n') == '-1\n'
    assert solve('3\n1 2 3\n4\n1 2 2 3\n') == '3\n'
    assert solve('2\n1 1000000000\n1\n1\n') == '0\n'
    assert solve('2\n1 1000000000\n1\n2\n') == '0\n'
    assert solve('2\n1 1000000000\n2\n1 2\n') == '999999999\n'
    assert solve('2\n1 1000000000\n3\n1 1 2\n') == '1999999998\n'
    assert solve('2\n1 1000000000\n3\n1 2 2\n') == '1999999998\n'
    assert solve('2\n1 1000000000\n4\n1 1 2 2\n') == '2999999997\n'
    assert solve('3\n1 3 11\n2\n1 2\n') == '2\n'
    assert solve('3\n1 3 11\n2\n2 3\n') == '8\n'
    assert solve('3\n1 3 11\n3\n1 2 3\n') == '10\n'
    assert solve('3\n1 3 11\n3\n1 2 2\n') == '4\n'
    assert solve('3\n1 3 11\n6\n1 1 2 2 2 3\n') == '22\n'
    assert solve('3\n1 3 11\n6\n1 2 2 2 3 3\n') == '28\n'
    assert solve('4\n2 3 5 7\n6\n1 2 2 3 3 4\n') == '-1\n'
    assert solve('4\n2 3 5 7\n9\n1 1 2 2 2 3 3 3 4\n') == '13\n'
    assert solve('4\n2 3 5 7\n8\n1 2 2 2 3 3 3 4\n') == '12\n'
    assert solve('6\n2 3 5 7 9 11\n11\n1 2 2 3 3 4 4 5 5 5 6\n') == '18\n'
    print('OK')

if __name__ == '__main__':
    main()
