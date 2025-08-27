import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 10\n') == '2'
    assert solve('21 31\n') == '9'
    assert solve('5 10\n') == '0'
    assert solve('1924 5834\n') == '31'
    assert solve('9911 666013\n') == '318140'
    assert solve('1 1\n') == '0'
    assert solve('69 4295\n') == '2044'
    assert solve('948248258 533435433\n') == '296190217'
    assert solve('953 1349\n') == '235'
    assert solve('999999973 800000007\n') == '199999823'
    assert solve('112342324 524224233\n') == '299539585'
    assert solve('1021211 59555555\n') == '309115'
    assert solve('1000000000 1000000000\n') == '0'
    assert solve('199999943 999999973\n') == '200000072'
    assert solve('2 999999973\n') == '191'
    assert solve('199999973 99999937\n') == '99'
    assert solve('851187514 983401693\n') == '74311739'
    assert solve('414459569 161124945\n') == '92209679'
    assert solve('59774131 414357411\n') == '11142525'
    assert solve('588854730 468415815\n') == '13339845'
    print('OK')

if __name__ == '__main__':
    main()
