import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n') == '10\n'
    assert solve('200000 1000000000\n') == '607923868\n'
    assert solve('15 6\n') == '22583772\n'
    assert solve('200000 2\n') == '55718971\n'
    assert solve('7 2\n') == '358\n'
    assert solve('7 3\n') == '1058\n'
    assert solve('7 4\n') == '1583\n'
    assert solve('7 5\n') == '1709\n'
    assert solve('7 6\n') == '1716\n'
    assert solve('7 7\n') == '1716\n'
    assert solve('7 8\n') == '1716\n'
    assert solve('163054 155757\n') == '659314386\n'
    assert solve('158942 102887\n') == '281211845\n'
    assert solve('173616 23227\n') == '664007103\n'
    assert solve('200000 3\n') == '103331976\n'
    assert solve('135945 124614\n') == '921267493\n'
    assert solve('151587 57277\n') == '589459041\n'
    assert solve('147231 63936\n') == '307691029\n'
    assert solve('90870 50046\n') == '127352547\n'
    assert solve('7145 1237\n') == '42662253\n'
    print('OK')

if __name__ == '__main__':
    main()
