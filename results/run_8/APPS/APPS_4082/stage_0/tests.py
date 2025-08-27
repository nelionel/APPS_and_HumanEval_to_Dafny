import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 2 5 3 4\n') == '4\n'
    assert solve('2\n1 2\n') == '2\n'
    assert solve('7\n6 5 4 3 2 4 3\n') == '2\n'
    assert solve('4\n6 5 4 3\n') == '1\n'
    assert solve('2\n2 1\n') == '1\n'
    assert solve('5\n111 111 100 22 3\n') == '1\n'
    assert solve('4\n26 18 26 9\n') == '2\n'
    assert solve('2\n1 1\n') == '1\n'
    assert solve('5\n1 2 3 4 4\n') == '4\n'
    assert solve('7\n5 2 3 4 5 6 3\n') == '5\n'
    assert solve('15\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1\n') == '1\n'
    assert solve('5\n7 6 5 6 1\n') == '2\n'
    assert solve('3\n2 1 2\n') == '2\n'
    assert solve('3\n3 2 1\n') == '1\n'
    assert solve('3\n2 2 1\n') == '1\n'
    assert solve('12\n123654 1 2 3 4 5 6 7 8 9 10 11\n') == '11\n'
    assert solve('11\n123654 1 2 3 4 5 6 7 8 9 10\n') == '10\n'
    assert solve('2\n7 6\n') == '1\n'
    assert solve('2\n2 2\n') == '1\n'
    assert solve('6\n6 6 6 6 6 6\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
