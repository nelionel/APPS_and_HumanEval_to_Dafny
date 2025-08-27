import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 1 4\n') == '6\n'
    assert solve('30 20 10\n') == '20\n'
    assert solve('1 4 100\n') == '99\n'
    assert solve('100 1 91\n') == '99\n'
    assert solve('1 45 100\n') == '99\n'
    assert solve('1 2 3\n') == '2\n'
    assert solve('71 85 88\n') == '17\n'
    assert solve('30 38 99\n') == '69\n'
    assert solve('23 82 95\n') == '72\n'
    assert solve('22 41 47\n') == '25\n'
    assert solve('9 94 77\n') == '85\n'
    assert solve('1 53 51\n') == '52\n'
    assert solve('25 97 93\n') == '72\n'
    assert solve('42 53 51\n') == '11\n'
    assert solve('81 96 94\n') == '15\n'
    assert solve('21 5 93\n') == '88\n'
    assert solve('50 13 75\n') == '62\n'
    assert solve('41 28 98\n') == '70\n'
    assert solve('69 46 82\n') == '36\n'
    assert solve('87 28 89\n') == '61\n'
    print('OK')

if __name__ == '__main__':
    main()
