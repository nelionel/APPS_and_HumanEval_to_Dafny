import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('432\n') == '435\n'
    assert solve('99\n') == '103\n'
    assert solve('237\n') == '237\n'
    assert solve('42\n') == '44\n'
    assert solve('1\n') == '4\n'
    assert solve('2\n') == '4\n'
    assert solve('1000\n') == '1003\n'
    assert solve('898\n') == '903\n'
    assert solve('997\n') == '1003\n'
    assert solve('999\n') == '1003\n'
    assert solve('399\n') == '400\n'
    assert solve('8\n') == '8\n'
    assert solve('120\n') == '121\n'
    assert solve('909\n') == '912\n'
    assert solve('9\n') == '13\n'
    assert solve('398\n') == '398\n'
    assert solve('7\n') == '8\n'
    assert solve('799\n') == '800\n'
    assert solve('970\n') == '970\n'
    assert solve('188\n') == '192\n'
    print('OK')

if __name__ == '__main__':
    main()
