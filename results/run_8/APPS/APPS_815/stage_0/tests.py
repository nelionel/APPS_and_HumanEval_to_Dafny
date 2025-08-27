import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('50 30 10 10\n') == '50\n30\n10\n'
    assert solve('100 50 10 21\n') == '-1\n'
    assert solve('100 50 19 10\n') == '100\n50\n19\n'
    assert solve('99 50 25 49\n') == '100\n99\n49\n'
    assert solve('3 2 1 1\n') == '4\n3\n1\n'
    assert solve('100 99 98 100\n') == '-1\n'
    assert solve('100 40 30 40\n') == '-1\n'
    assert solve('100 50 19 25\n') == '100\n51\n25\n'
    assert solve('100 50 19 30\n') == '100\n61\n30\n'
    assert solve('49 48 25 49\n') == '-1\n'
    assert solve('48 47 23 46\n') == '94\n93\n46\n'
    assert solve('37 23 16 20\n') == '42\n41\n20\n'
    assert solve('98 2 1 1\n') == '98\n3\n1\n'
    assert solve('99 22 13 14\n') == '99\n29\n14\n'
    assert solve('97 95 3 2\n') == '97\n95\n3\n'
    assert solve('27 3 2 3\n') == '-1\n'
    assert solve('13 7 6 2\n') == '-1\n'
    assert solve('19 17 11 6\n') == '19\n17\n11\n'
    assert solve('15 6 4 5\n') == '15\n11\n5\n'
    assert solve('21 3 1 3\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
