import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == '2\n'
    assert solve('2\n') == '3\n'
    assert solve('4\n') == '4\n'
    assert solve('14\n') == '8\n'
    assert solve('41\n') == '13\n'
    assert solve('51\n') == '15\n'
    assert solve('776\n') == '56\n'
    assert solve('116\n') == '22\n'
    assert solve('972\n') == '63\n'
    assert solve('3517\n') == '119\n'
    assert solve('3776\n') == '123\n'
    assert solve('4035\n') == '128\n'
    assert solve('35997\n') == '380\n'
    assert solve('61669\n') == '497\n'
    assert solve('87341\n') == '592\n'
    assert solve('398223\n') == '1263\n'
    assert solve('772168\n') == '1758\n'
    assert solve('423353776\n') == '41152\n'
    assert solve('999950884\n') == '63244\n'
    assert solve('1000000000\n') == '63246\n'
    print('OK')

if __name__ == '__main__':
    main()
