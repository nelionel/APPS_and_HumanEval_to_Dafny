import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n5 2\n3 1\n4 2\n') == '2\n'
    assert solve('3\n6 1\n5 2\n4 3\n') == '6\n'
    assert solve('1\n1000000000 999999999\n') == '999999999\n'
    assert solve('1\n2 1\n') == '1\n'
    assert solve('2\n3 2\n3 2\n') == '2\n'
    assert solve('5\n4 3\n4 2\n4 1\n4 1\n4 1\n') == '3\n'
    assert solve('6\n12 11\n10 9\n8 7\n6 5\n4 3\n2 1\n') == '11\n'
    assert solve('2\n3 1\n3 2\n') == '2\n'
    assert solve('2\n4 2\n4 1\n') == '2\n'
    assert solve('2\n5 2\n5 1\n') == '2\n'
    assert solve('6\n3 1\n3 2\n4 1\n4 2\n5 4\n5 4\n') == '4\n'
    assert solve('3\n3 2\n4 1\n100 10\n') == '10\n'
    assert solve('3\n4 3\n5 2\n10 8\n') == '8\n'
    assert solve('5\n6 5\n6 4\n6 3\n6 2\n6 1\n') == '5\n'
    assert solve('3\n5 4\n6 3\n8 7\n') == '7\n'
    assert solve('4\n7 1\n7 3\n8 2\n9 8\n') == '8\n'
    assert solve('3\n3 2\n4 1\n10 5\n') == '5\n'
    assert solve('3\n5 4\n6 3\n11 10\n') == '10\n'
    assert solve('4\n2 1\n3 2\n4 1\n6 5\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
