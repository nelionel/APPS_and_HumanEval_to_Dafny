import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 2 3 4 5\n1 2\n2 3\n3 4\n4 5\n') == '5'
    assert solve('7\n38 -29 87 93 39 28 -55\n1 2\n2 5\n3 2\n2 4\n1 7\n7 6\n') == '93'
    assert solve('5\n1 2 7 6 7\n1 5\n5 3\n3 4\n2 4\n') == '8'
    assert solve('3\n2 2 2\n3 2\n1 2\n') == '3'
    assert solve('3\n999397 999397 999397\n2 3\n2 1\n') == '999398'
    assert solve('5\n1000000000 0 1000000000 0 1000000000\n1 2\n2 3\n3 4\n4 5\n') == '1000000002'
    assert solve('10\n-1000000000 -1000000000 -1000000000 -1000000000 -1000000000 -1000000000 -1000000000 -1000000000 -1000000000 -1000000000\n10 3\n7 4\n2 6\n9 2\n5 10\n1 8\n7 8\n7 2\n10 6\n') == '-999999998'
    assert solve('1\n0\n') == '0'
    assert solve('2\n0 0\n2 1\n') == '1'
    assert solve('3\n0 0 0\n1 3\n2 3\n') == '1'
    assert solve('1\n0\n') == '0'
    assert solve('2\n0 0\n2 1\n') == '1'
    assert solve('2\n0 1\n2 1\n') == '1'
    assert solve('3\n0 0 0\n1 3\n2 3\n') == '1'
    assert solve('3\n1 0 0\n2 1\n3 2\n') == '2'
    assert solve('3\n-2 -2 2\n1 3\n2 1\n') == '2'
    assert solve('4\n0 0 0 0\n2 4\n1 4\n3 2\n') == '2'
    assert solve('4\n0 0 0 -1\n3 1\n4 1\n2 4\n') == '2'
    assert solve('4\n1 -2 2 2\n4 3\n2 4\n1 2\n') == '3'
    assert solve('5\n0 0 0 0 0\n3 2\n1 2\n5 1\n4 2\n') == '2'
    print('OK')

if __name__ == '__main__':
    main()
