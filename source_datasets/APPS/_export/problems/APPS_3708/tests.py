import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 2\n1 3\n1 4\n') == '6\n'
    assert solve('7 8\n1 6\n2 6\n3 5\n3 6\n4 3\n5 1\n5 2\n5 3\n') == '12\n'
    assert solve('2 2\n1 2\n2 1\n') == '-1\n'
    assert solve('1000000000 9\n1 2\n3 1\n3 2\n999999998 999999999\n999999998 1000000000\n999999999 999999999\n999999999 999999997\n1000000000 999999996\n1000000000 999999997\n') == '1999999998\n'
    assert solve('1000000000 10\n1 2\n3 1\n3 2\n999999998 999999999\n999999998 1000000000\n999999999 999999999\n999999999 999999997\n1000000000 999999996\n1000000000 999999997\n999999999 999999998\n') == '-1\n'
    assert solve('3 3\n1 2\n2 2\n2 1\n') == '-1\n'
    assert solve('2 1\n1 2\n') == '2\n'
    assert solve('6 6\n2 5\n2 3\n4 2\n3 5\n6 4\n1 2\n') == '10\n'
    assert solve('7 12\n6 1\n6 2\n1 6\n7 5\n2 3\n5 4\n4 2\n1 2\n3 5\n1 4\n6 5\n4 7\n') == '12\n'
    assert solve('7 11\n4 5\n3 5\n5 4\n6 1\n3 1\n2 1\n4 1\n4 2\n2 3\n3 7\n5 6\n') == '12\n'
    assert solve('8 2\n7 2\n5 2\n') == '14\n'
    assert solve('8 6\n3 6\n2 3\n5 5\n3 1\n4 7\n6 3\n') == '14\n'
    assert solve('9 15\n1 8\n2 5\n2 8\n3 5\n3 7\n4 5\n4 8\n5 2\n5 3\n6 5\n6 6\n8 2\n8 8\n9 1\n9 5\n') == '16\n'
    assert solve('9 7\n9 5\n5 7\n2 6\n2 3\n1 8\n7 7\n9 1\n') == '16\n'
    assert solve('10 12\n2 8\n3 4\n6 8\n4 5\n1 4\n5 6\n3 3\n6 4\n4 3\n5 3\n9 5\n10 2\n') == '18\n'
    assert solve('10 23\n9 4\n10 7\n10 3\n6 9\n10 1\n2 2\n9 8\n7 1\n2 10\n3 8\n8 9\n8 10\n7 7\n10 6\n3 3\n8 6\n2 9\n10 5\n5 2\n6 10\n6 2\n5 6\n5 5\n') == '-1\n'
    assert solve('11 11\n2 2\n7 10\n5 6\n5 5\n1 8\n2 3\n1 3\n7 8\n9 5\n8 2\n1 4\n') == '20\n'
    assert solve('2 1\n2 2\n') == '-1\n'
    assert solve('11 6\n4 2\n1 11\n5 3\n4 9\n8 10\n2 5\n') == '20\n'
    assert solve('12 1\n7 4\n') == '22\n'
    print('OK')

if __name__ == '__main__':
    main()
