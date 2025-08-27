import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 10\n4 6 7\n') == '8\n'
    assert solve('2 12\n1 10\n') == '9\n'
    assert solve('2 7\n3 4\n') == '6\n'
    assert solve('1 2\n1\n') == '1\n'
    assert solve('5 10\n1 3 5 6 8\n') == '6\n'
    assert solve('7 1000000000\n1 10001 10011 20011 20021 40021 40031\n') == '999999969\n'
    assert solve('7 1000000000\n3 10001 10011 20011 20021 40021 40031\n') == '999999969\n'
    assert solve('1 10\n1\n') == '9\n'
    assert solve('1 10000000\n1\n') == '9999999\n'
    assert solve('1 8\n1\n') == '7\n'
    assert solve('7 17\n1 5 9 10 11 14 16\n') == '9\n'
    assert solve('4 17\n1 5 9 10\n') == '12\n'
    assert solve('5 12\n1 2 3 4 5\n') == '9\n'
    assert solve('2 1000000000\n100 111\n') == '999999989\n'
    assert solve('3 90591\n90579 90580 90581\n') == '90589\n'
    assert solve('5 16\n1 2 3 4 5\n') == '13\n'
    assert solve('6 981231233\n1 6 15 30 130 1875\n') == '981229468\n'
    assert solve('1 3\n1\n') == '2\n'
    assert solve('3 12\n4 7 11\n') == '8\n'
    assert solve('1 100000\n1\n') == '99999\n'
    print('OK')

if __name__ == '__main__':
    main()
