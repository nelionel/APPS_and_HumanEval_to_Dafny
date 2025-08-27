import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('x\n') == 'x\n'
    assert solve('yxyxy\n') == 'y\n'
    assert solve('xxxxxy\n') == 'xxxx\n'
    assert solve('yxyyxyyx\n') == 'yy\n'
    assert solve('yxxyxyx\n') == 'x\n'
    assert solve('xxx\n') == 'xxx\n'
    assert solve('xxyxx\n') == 'xxx\n'
    assert solve('xxxyx\n') == 'xxx\n'
    assert solve('yxxxx\n') == 'xxx\n'
    assert solve('xyyxyyyyyxxxxxxxyxyxyyxyyxyyxxyxyxyxxxyxxy\n') == 'xx\n'
    assert solve('xyyxyyyyyxxxxxxxyxyxyyxyyxyyxxyxyxyxxxyxxy\n') == 'xx\n'
    assert solve('xxxxxxxxxxxyxyyxxxxyxxxxxyxxxxxyxxxxxxxxyx\n') == 'xxxxxxxxxxxxxxxxxxxxxxxxxxxx\n'
    assert solve('xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n') == 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n'
    assert solve('yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy\n') == 'yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy\n'
    print('OK')

if __name__ == '__main__':
    main()
