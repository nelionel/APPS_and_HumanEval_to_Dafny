import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 3\n2 6\n0 4\n3 3\n') == '1\n'
    assert solve('5\n2 6\n1 3\n0 4\n1 20\n0 4\n') == '2\n'
    assert solve('3\n4 5\n1 2\n9 20\n') == '0\n'
    assert solve('2\n3 10\n1 5\n') == '7\n'
    assert solve('3\n1 5\n1 5\n6 10\n') == '4\n'
    assert solve('3\n6 10\n6 10\n1 5\n') == '4\n'
    assert solve('3\n6 10\n4 8\n5 9\n') == '3\n'
    assert solve('3\n1 10\n11 100\n50 51\n') == '1\n'
    assert solve('3\n3 4\n2 10\n2 10\n') == '8\n'
    assert solve('4\n1 4\n2 5\n1 5\n2 5\n') == '3\n'
    assert solve('4\n0 11\n10 16\n11 15\n12 14\n') == '2\n'
    assert solve('3\n1 2\n5 9\n8 28\n') == '1\n'
    assert solve('2\n1 10\n2 5\n') == '9\n'
    assert solve('2\n1 4\n2 3\n') == '3\n'
    assert solve('3\n1 20\n2 19\n10 11\n') == '17\n'
    assert solve('3\n1 7\n2 3\n4 10\n') == '3\n'
    assert solve('3\n1 6\n2 7\n4 4\n') == '4\n'
    assert solve('2\n3 4\n2 5\n') == '3\n'
    assert solve('2\n2 3\n1 6\n') == '5\n'
    assert solve('3\n101 200\n1 100\n2 3\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
