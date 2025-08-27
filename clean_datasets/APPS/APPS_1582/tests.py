import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('25\n') == '17\n'
    assert solve('1\n') == '1\n'
    assert solve('100\n') == '108\n'
    assert solve('2020\n') == '40812\n'
    assert solve('200000\n') == '400000008\n'
    assert solve('199972\n') == '399904458\n'
    assert solve('199912\n') == '399664518\n'
    assert solve('199903\n') == '399626757\n'
    assert solve('199927\n') == '399715613\n'
    assert solve('199916\n') == '399673406\n'
    assert solve('1991\n') == '39832\n'
    assert solve('1959\n') == '38424\n'
    assert solve('1985\n') == '39521\n'
    assert solve('1960\n') == '38424\n'
    assert solve('1957\n') == '38380\n'
    print('OK')

if __name__ == '__main__':
    main()
