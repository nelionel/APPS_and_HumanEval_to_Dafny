import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n') == '3\n'
    assert solve('100\n') == '473\n'
    assert solve('1000000\n') == '13969985\n'
    assert solve('9\n') == '20\n'
    assert solve('966\n') == '6781\n'
    assert solve('910\n') == '6330\n'
    assert solve('800\n') == '5464\n'
    assert solve('950\n') == '6654\n'
    assert solve('295\n') == '1721\n'
    assert solve('638\n') == '4213\n'
    assert solve('793\n') == '5420\n'
    assert solve('656\n') == '4349\n'
    assert solve('113\n') == '552\n'
    assert solve('2\n') == '1\n'
    assert solve('105008\n') == '1230314\n'
    assert solve('877046\n') == '12137262\n'
    assert solve('333589\n') == '4293971\n'
    assert solve('120184\n') == '1424302\n'
    assert solve('21180\n') == '214235\n'
    assert solve('720720\n') == '9832252\n'
    print('OK')

if __name__ == '__main__':
    main()
