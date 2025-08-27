import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 2\n') == '4\n'
    assert solve('8 1\n') == '5\n'
    assert solve('32 5\n') == '12\n'
    assert solve('1024 1024\n') == '1024\n'
    assert solve('58044 52909\n') == '53010\n'
    assert solve('996478063 658866858\n') == '658892843\n'
    assert solve('570441179141911871 511467058318039545\n') == '511467058661475480\n'
    assert solve('1 1\n') == '1\n'
    assert solve('1000000000000000000 1000000000000000000\n') == '1000000000000000000\n'
    assert solve('1000000000000000000 999999999999997145\n') == '999999999999997221\n'
    assert solve('1 1000000000000000000\n') == '1\n'
    assert solve('1000000000000000000 1\n') == '1414213563\n'
    assert solve('999999998765257149 10\n') == '1414213571\n'
    assert solve('999999998765257150 10\n') == '1414213571\n'
    assert solve('999999998765257151 10\n') == '1414213571\n'
    assert solve('999999998765257152 10\n') == '1414213572\n'
    assert solve('999999998765257153 10\n') == '1414213572\n'
    assert solve('762078938126917521 107528\n') == '1234675418\n'
    assert solve('762078938126917522 107528\n') == '1234675418\n'
    assert solve('762078938126917523 107528\n') == '1234675418\n'
    print('OK')

if __name__ == '__main__':
    main()
