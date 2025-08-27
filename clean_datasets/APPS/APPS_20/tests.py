import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('05:39\n') == '11\n'
    assert solve('13:31\n') == '0\n'
    assert solve('23:59\n') == '1\n'
    assert solve('13:32\n') == '69\n'
    assert solve('14:40\n') == '1\n'
    assert solve('14:00\n') == '41\n'
    assert solve('05:50\n') == '0\n'
    assert solve('12:22\n') == '69\n'
    assert solve('12:34\n') == '57\n'
    assert solve('05:30\n') == '20\n'
    assert solve('14:14\n') == '27\n'
    assert solve('01:10\n') == '0\n'
    assert solve('02:20\n') == '0\n'
    assert solve('03:30\n') == '0\n'
    assert solve('04:40\n') == '0\n'
    assert solve('10:01\n') == '0\n'
    assert solve('11:11\n') == '0\n'
    assert solve('12:21\n') == '0\n'
    assert solve('14:41\n') == '0\n'
    assert solve('15:51\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
