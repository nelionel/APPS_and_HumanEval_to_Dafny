import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 5\n') == '3\n6 1 3'
    assert solve('2 4\n') == '3\n1 3 1 '
    assert solve('1 1\n') == '0\n'
    assert solve('4 12\n') == '7\n1 3 1 7 1 3 1 '
    assert solve('6 49\n') == '31\n1 3 1 7 1 3 1 15 1 3 1 7 1 3 1 31 1 3 1 7 1 3 1 15 1 3 1 7 1 3 1 '
    assert solve('1 2\n') == '1\n1 '
    assert solve('2 3\n') == '1\n1 '
    assert solve('2 1\n') == '1\n2 '
    assert solve('2 207745\n') == '3\n1 3 1 '
    assert solve('3 6\n') == '3\n1 3 1 '
    assert solve('3 4\n') == '3\n1 3 1 '
    assert solve('3 26412\n') == '7\n1 3 1 7 1 3 1 '
    assert solve('4 3\n') == '7\n1 5 1 13 1 5 1 '
    assert solve('4 11\n') == '7\n1 3 1 7 1 3 1 '
    assert solve('4 68366\n') == '15\n1 3 1 7 1 3 1 15 1 3 1 7 1 3 1 '
    assert solve('5 13\n') == '15\n1 3 1 7 1 3 1 23 1 3 1 7 1 3 1 '
    assert solve('5 4\n') == '15\n1 3 1 11 1 3 1 27 1 3 1 11 1 3 1 '
    assert solve('5 241483\n') == '31\n1 3 1 7 1 3 1 15 1 3 1 7 1 3 1 31 1 3 1 7 1 3 1 15 1 3 1 7 1 3 1 '
    assert solve('6 48\n') == '31\n1 3 1 7 1 3 1 15 1 3 1 7 1 3 1 31 1 3 1 7 1 3 1 15 1 3 1 7 1 3 1 '
    assert solve('6 63\n') == '31\n1 3 1 7 1 3 1 15 1 3 1 7 1 3 1 31 1 3 1 7 1 3 1 15 1 3 1 7 1 3 1 '
    print('OK')

if __name__ == '__main__':
    main()
