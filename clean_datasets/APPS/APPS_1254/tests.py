import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 3\n2 6\n3 6\n2 5\n3 5\n1 9\n3 1\n') == '22\n'
    assert solve('5 3\n2 6\n3 6\n2 5\n3 5\n1 11\n') == '23\n'
    assert solve('5 2\n1 -1\n1 -5\n2 -1\n2 -1\n1 -10\n') == '0\n'
    assert solve('6 2\n1 6\n1 -5\n2 6\n2 6\n1 -7\n2 -7\n') == '13\n'
    assert solve('1 100000\n100000 10000\n') == '10000\n'
    assert solve('1 1\n1 -1\n') == '0\n'
    assert solve('4 4\n1 10\n1 2\n2 -1\n2 1\n') == '12\n'
    assert solve('6 3\n1 10\n1 20\n2 10\n2 20\n3 4\n3 -10\n') == '60\n'
    assert solve('6 3\n1 3\n1 -4\n2 200\n2 200\n3 300\n3 300\n') == '1000\n'
    assert solve('8 2\n1 5\n1 5\n1 5\n1 5\n2 -5\n2 -5\n2 -5\n2 -5\n') == '20\n'
    assert solve('6 3\n1 6\n2 -5\n2 8\n1 6\n3 -1\n3 0\n') == '15\n'
    assert solve('9 4\n4 2\n4 4\n1 2\n4 2\n4 1\n3 0\n3 0\n1 4\n4 4\n') == '14\n'
    assert solve('8 4\n2 0\n3 9\n3 5\n1 0\n2 8\n1 -2\n2 4\n4 -1\n') == '26\n'
    assert solve('18 9\n7 7\n5 1\n1 2\n7 7\n8 8\n8 7\n4 7\n8 3\n9 5\n4 8\n6 -2\n6 -2\n8 0\n9 0\n4 7\n7 8\n3 -1\n4 4\n') == '62\n'
    assert solve('2 6\n5 3\n5 3\n') == '6\n'
    assert solve('15 9\n9 0\n5 3\n2 -1\n2 -1\n6 -1\n9 -2\n6 0\n6 2\n1 -2\n1 2\n2 -1\n7 -2\n1 1\n6 -2\n2 -2\n') == '7\n'
    assert solve('19 2\n1 2\n1 -3\n1 -1\n1 -2\n2 0\n1 -2\n1 -3\n2 -2\n2 -4\n2 -3\n2 0\n1 2\n1 -1\n1 -2\n1 -3\n1 -4\n2 2\n1 1\n1 -4\n') == '7\n'
    assert solve('15 4\n3 8\n1 8\n3 8\n1 6\n1 8\n3 7\n3 7\n4 7\n1 6\n4 7\n2 7\n4 6\n4 6\n3 7\n1 7\n') == '85\n'
    assert solve('13 8\n5 0\n6 1\n5 2\n4 -1\n5 -1\n1 1\n8 1\n6 1\n2 2\n2 0\n1 -1\n2 2\n5 1\n') == '9\n'
    assert solve('6 10\n6 5\n6 7\n10 8\n3 5\n3 8\n8 7\n') == '30\n'
    print('OK')

if __name__ == '__main__':
    main()
