import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('11\n') == '9\n'
    assert solve('136\n') == '46\n'
    assert solve('100000\n') == '90909\n'
    assert solve('1\n') == '1\n'
    assert solve('9\n') == '9\n'
    assert solve('10\n') == '9\n'
    assert solve('99\n') == '9\n'
    assert solve('100\n') == '10\n'
    assert solve('3124\n') == '909\n'
    assert solve('10000\n') == '910\n'
    assert solve('45901\n') == '36811\n'
    assert solve('99924\n') == '90834\n'
    assert solve('99999\n') == '90909\n'
    print('OK')

if __name__ == '__main__':
    main()
