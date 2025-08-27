import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 6\n') == '4\n'
    assert solve('3 12\n') == '18\n'
    assert solve('100000 1000000000\n') == '957870001\n'
    assert solve('75 522\n') == '16031250\n'
    assert solve('45 426\n') == '91125\n'
    assert solve('81 772\n') == '269001\n'
    assert solve('90629 433933447\n') == '766717452\n'
    assert solve('47202 262703497\n') == '228028790\n'
    assert solve('94325 971407775\n') == '108517928\n'
    assert solve('100000 731963982\n') == '4900\n'
    assert solve('100000 450968417\n') == '993000007\n'
    assert solve('100000 654885000\n') == '888903730\n'
    assert solve('100000 497668710\n') == '999983200\n'
    assert solve('100000 588153930\n') == '999983200\n'
    assert solve('100000 380570190\n') == '999983200\n'
    assert solve('100000 588153930\n') == '999983200\n'
    assert solve('100000 924241890\n') == '999983200\n'
    assert solve('100000 380570190\n') == '999983200\n'
    assert solve('100000 223092870\n') == '999983200\n'
    assert solve('100000 340510170\n') == '999983200\n'
    print('OK')

if __name__ == '__main__':
    main()
