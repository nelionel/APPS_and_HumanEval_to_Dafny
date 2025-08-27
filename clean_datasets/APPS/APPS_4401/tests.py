import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 2 3\n') == '3 1 2\n'
    assert solve('100 100 100\n') == '100 100 100\n'
    assert solve('41 59 31\n') == '31 41 59\n'
    assert solve('22 75 26\n') == '26 22 75\n'
    assert solve('45 72 81\n') == '81 45 72\n'
    assert solve('47 29 97\n') == '97 47 29\n'
    assert solve('2 75 25\n') == '25 2 75\n'
    assert solve('82 84 17\n') == '17 82 84\n'
    print('OK')

if __name__ == '__main__':
    main()
