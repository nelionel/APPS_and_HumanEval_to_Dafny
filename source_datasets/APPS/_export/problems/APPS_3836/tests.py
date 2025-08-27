import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n11 6\n10 4\n01 3\n00 3\n00 7\n00 9\n') == '22\n'
    assert solve('5\n11 1\n01 1\n00 100\n10 1\n01 1\n') == '103\n'
    assert solve('6\n11 19\n10 22\n00 18\n00 29\n11 29\n10 28\n') == '105\n'
    assert solve('3\n00 5000\n00 5000\n00 5000\n') == '0\n'
    assert solve('1\n00 1\n') == '0\n'
    assert solve('1\n00 4\n') == '0\n'
    assert solve('1\n11 15\n') == '15\n'
    assert solve('2\n00 1\n10 1\n') == '0\n'
    assert solve('2\n00 2\n11 1\n') == '3\n'
    assert solve('2\n01 13\n11 3\n') == '16\n'
    assert solve('3\n11 1\n00 1\n00 1\n') == '2\n'
    assert solve('3\n10 4\n00 1\n01 3\n') == '7\n'
    assert solve('3\n01 11\n10 15\n11 10\n') == '36\n'
    assert solve('4\n11 1\n00 1\n11 1\n00 1\n') == '4\n'
    assert solve('4\n10 3\n10 4\n01 3\n11 3\n') == '13\n'
    assert solve('4\n00 10\n00 3\n00 16\n00 13\n') == '0\n'
    assert solve('5\n01 1\n01 1\n10 1\n10 1\n01 1\n') == '4\n'
    assert solve('5\n11 1\n01 1\n10 2\n01 2\n00 1\n') == '6\n'
    assert solve('5\n11 12\n10 16\n11 16\n00 15\n11 15\n') == '74\n'
    assert solve('6\n11 1\n00 1\n00 1\n00 1\n00 1\n00 1\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
