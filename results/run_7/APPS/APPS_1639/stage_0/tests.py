import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n2 2 1 3 4 1\n') == '3'
    assert solve('3\n2 2 9\n') == '3'
    assert solve('5\n10 100 111 1 2\n') == '3'
    assert solve('10\n1 2 3 4 1 2 3 4 5 6\n') == '6'
    assert solve('50\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1\n') == '50'
    assert solve('100\n1 838 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1 605 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1 27 533 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1 835 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1 992\n') == '42'
    assert solve('1\n1\n') == '1'
    assert solve('2\n1 1\n') == '2'
    assert solve('6\n5 4 3 2 1 2\n') == '2'
    assert solve('9\n1 2 3 4 5 6 7 8 9\n') == '9'
    assert solve('7\n99 100 1 2 3 4 5\n') == '5'
    assert solve('5\n3 3 1 2 3\n') == '3'
    assert solve('1\n100\n') == '1'
    assert solve('1\n5\n') == '1'
    print('OK')

if __name__ == '__main__':
    main()
