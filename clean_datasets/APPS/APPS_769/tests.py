import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 2 0\n') == '2'
    assert solve('2 3 7\n') == '-1'
    assert solve('1 100000 1\n') == '5'
    assert solve('1 7 7\n') == '6'
    assert solve('99999 100000 8\n') == '-1'
    assert solve('44102 73848 2\n') == '132'
    assert solve('7 31 3\n') == '15'
    assert solve('8880 81608 9\n') == '161'
    assert solve('4942 62768 5\n') == '122'
    assert solve('69168 84860 4\n') == '107'
    assert solve('971 1883 3\n') == '130'
    assert solve('1636 3269 6\n') == '150'
    assert solve('6873 7769 3\n') == '163'
    assert solve('13805 15538 3\n') == '164'
    assert solve('10958 21926 3\n') == '117'
    assert solve('8 51 0\n') == '10'
    assert solve('1 10 1\n') == '1'
    assert solve('1 9 0\n') == '-1'
    assert solve('53 101 6\n') == '-1'
    assert solve('1 10001 9\n') == '5'
    print('OK')

if __name__ == '__main__':
    main()
