import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('abac\n') == '3\nL 2\nR 2\nR 7\n'
    assert solve('acccc\n') == '3\nL 2\nR 2\nR 9\n'
    assert solve('hannah\n') == '3\nL 2\nR 2\nR 11\n'
    assert solve('vux\n') == '3\nL 2\nR 2\nR 5\n'
    assert solve('evmo\n') == '3\nL 2\nR 2\nR 7\n'
    assert solve('nxccb\n') == '3\nL 2\nR 2\nR 9\n'
    assert solve('vyppyq\n') == '3\nL 2\nR 2\nR 11\n'
    assert solve('eaebyud\n') == '3\nL 2\nR 2\nR 13\n'
    assert solve('mcrpwaao\n') == '3\nL 2\nR 2\nR 15\n'
    assert solve('vdgcwgxbh\n') == '3\nL 2\nR 2\nR 17\n'
    assert solve('ittmcsvmoa\n') == '3\nL 2\nR 2\nR 19\n'
    assert solve('dasca\n') == '3\nL 2\nR 2\nR 9\n'
    assert solve('tifui\n') == '3\nL 2\nR 2\nR 9\n'
    print('OK')

if __name__ == '__main__':
    main()
