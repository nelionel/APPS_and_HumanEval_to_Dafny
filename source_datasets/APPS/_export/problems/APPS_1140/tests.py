import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n1 2\n') == '1 1'
    assert solve('3\n1 4 5\n') == '4 1'
    assert solve('5\n3 1 2 3 1\n') == '2 4'
    assert solve('2\n1 1\n') == '0 1'
    assert solve('3\n1 1 1\n') == '0 3'
    assert solve('4\n1 1 1 1\n') == '0 6'
    assert solve('5\n1 1 1 1 1\n') == '0 10'
    assert solve('5\n2 2 2 2 2\n') == '0 10'
    assert solve('10\n2 2 2 2 2 2 2 2 2 2\n') == '0 45'
    assert solve('3\n2 2 2\n') == '0 3'
    assert solve('3\n3 3 3\n') == '0 3'
    assert solve('2\n10000000 100000000\n') == '90000000 1'
    assert solve('5\n5 5 5 5 5\n') == '0 10'
    assert solve('5\n3 3 3 3 3\n') == '0 10'
    assert solve('6\n1 1 1 1 1 1\n') == '0 15'
    assert solve('2\n5 6\n') == '1 1'
    assert solve('10\n1 1 1 1 1 1 1 1 1 1\n') == '0 45'
    assert solve('10\n1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000\n') == '0 45'
    assert solve('4\n4 4 4 4\n') == '0 6'
    assert solve('7\n1 1 1 1 1 1 1\n') == '0 21'
    print('OK')

if __name__ == '__main__':
    main()
