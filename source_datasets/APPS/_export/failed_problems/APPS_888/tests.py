import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n4 2 1 3\n3 2 4 1\n') == '3\n2\n3 4\n1 3\n'
    assert solve('1\n1\n1\n') == '0\n0\n'
    assert solve('2\n1 2\n1 2\n') == '0\n0\n'
    assert solve('3\n3 2 1\n1 3 2\n') == '2\n2\n2 3\n1 2\n'
    assert solve('6\n4 5 2 6 3 1\n1 5 2 4 6 3\n') == '5\n3\n5 6\n4 5\n1 4\n'
    assert solve('7\n7 4 6 2 5 1 3\n7 5 6 1 3 2 4\n') == '7\n5\n2 5\n5 6\n6 7\n4 5\n5 6\n'
    assert solve('10\n5 1 6 2 8 3 4 10 9 7\n5 1 6 2 8 3 4 10 9 7\n') == '0\n0\n'
    assert solve('9\n1 6 4 5 9 8 7 3 2\n2 3 7 8 9 5 4 6 1\n') == '20\n4\n1 9\n2 8\n3 7\n4 6\n'
    assert solve('8\n5 8 3 7 6 1 2 4\n1 2 4 5 8 3 7 6\n') == '15\n15\n5 6\n6 7\n7 8\n4 5\n5 6\n6 7\n3 4\n4 5\n5 6\n2 3\n3 4\n4 5\n1 2\n2 3\n3 4\n'
    assert solve('11\n2 7 4 1 5 9 6 11 8 10 3\n7 4 1 5 9 6 11 8 10 3 2\n') == '10\n10\n1 2\n2 3\n3 4\n4 5\n5 6\n6 7\n7 8\n8 9\n9 10\n10 11\n'
    assert solve('12\n3 4 10 1 2 6 7 9 12 5 8 11\n5 8 11 3 4 10 1 2 6 7 9 12\n') == '27\n27\n9 10\n10 11\n11 12\n8 9\n9 10\n10 11\n7 8\n8 9\n9 10\n6 7\n7 8\n8 9\n5 6\n6 7\n7 8\n4 5\n5 6\n6 7\n3 4\n4 5\n5 6\n2 3\n3 4\n4 5\n1 2\n2 3\n3 4\n'
    assert solve('10\n6 9 8 10 4 3 7 1 5 2\n6 1 7 9 4 8 3 10 5 2\n') == '10\n6\n4 7\n7 8\n6 7\n3 4\n4 6\n2 4\n'
    assert solve('10\n7 10 5 8 9 3 4 6 1 2\n7 10 5 8 9 3 4 6 1 2\n') == '0\n0\n'
    assert solve('4\n3 1 4 2\n4 3 2 1\n') == '3\n3\n2 3\n3 4\n1 2\n'
    assert solve('5\n5 1 3 4 2\n1 3 5 4 2\n') == '2\n2\n1 2\n2 3\n'
    assert solve('2\n1 2\n2 1\n') == '1\n1\n1 2\n'
    assert solve('3\n1 3 2\n3 1 2\n') == '1\n1\n1 2\n'
    assert solve('4\n3 1 4 2\n2 4 1 3\n') == '4\n2\n1 4\n2 3\n'
    assert solve('5\n2 1 3 4 5\n5 1 3 4 2\n') == '4\n1\n1 5\n'
    assert solve('6\n5 2 3 4 6 1\n1 4 3 6 5 2\n') == '8\n4\n2 4\n4 5\n5 6\n1 5\n'
    print('OK')

if __name__ == '__main__':
    main()
