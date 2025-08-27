import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('ApPLe\n') == 'ApPLe\n'
    assert solve('konjac\n') == 'Konjac\n'
    assert solve('a\n') == 'A\n'
    assert solve('A\n') == 'A\n'
    assert solve('z\n') == 'Z\n'
    assert solve('ABACABA\n') == 'ABACABA\n'
    assert solve('P\n') == 'P\n'
    assert solve('Xyzzy\n') == 'Xyzzy\n'
    assert solve('Zzz\n') == 'Zzz\n'
    assert solve('Zp\n') == 'Zp\n'
    print('OK')

if __name__ == '__main__':
    main()
