import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1\n') == '3\n'
    assert solve('1 2\n') == '5\n'
    assert solve('2 1\n') == '2\n'
    assert solve('2 2\n') == '3\n'
    assert solve('2 3\n') == '4\n'
    assert solve('4 1\n') == '1\n'
    assert solve('5 1\n') == '1\n'
    assert solve('5 2\n') == '1\n'
    assert solve('5 3\n') == '2\n'
    assert solve('5 4\n') == '2\n'
    assert solve('5 5\n') == '3\n'
    assert solve('5 6\n') == '3\n'
    assert solve('5 9\n') == '4\n'
    assert solve('5 10\n') == '5\n'
    assert solve('5 11\n') == '5\n'
    assert solve('674098 1358794\n') == '5\n'
    assert solve('3983458 7761504\n') == '5\n'
    assert solve('4841874 9131511\n') == '5\n'
    assert solve('667586 5534221\n') == '17\n'
    assert solve('1526002 6904227\n') == '10\n'
    print('OK')

if __name__ == '__main__':
    main()
