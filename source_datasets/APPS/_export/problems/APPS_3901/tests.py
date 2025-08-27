import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n2 2 3 4 6\n') == '5\n'
    assert solve('4\n2 4 6 8\n') == '-1\n'
    assert solve('3\n2 6 9\n') == '4\n'
    assert solve('15\n10 10 10 10 10 10 21 21 21 21 21 21 21 21 21\n') == '15\n'
    assert solve('12\n10 10 14 14 14 14 14 14 14 14 21 21\n') == '20\n'
    assert solve('5\n10 10 14 21 21\n') == '6\n'
    assert solve('9\n10 10 10 10 10 14 14 21 21\n') == '11\n'
    assert solve('9\n10 10 10 10 10 10 10 10 21\n') == '9\n'
    assert solve('13\n10 10 10 15 15 15 15 15 15 15 15 21 21\n') == '21\n'
    assert solve('15\n10 10 10 10 10 10 10 10 10 10 10 10 15 15 21\n') == '17\n'
    assert solve('4\n1 1 1 1\n') == '0\n'
    assert solve('1\n3\n') == '-1\n'
    assert solve('2\n1 1\n') == '0\n'
    assert solve('2\n1000000000 1000000000\n') == '-1\n'
    assert solve('1\n1000000000\n') == '-1\n'
    assert solve('1\n1\n') == '0\n'
    assert solve('3\n42 15 35\n') == '4\n'
    assert solve('3\n6 10 15\n') == '4\n'
    assert solve('4\n2 1 1 1\n') == '1\n'
    assert solve('5\n2 1 1 1 2\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
