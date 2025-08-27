import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('33\n') == '0 A\n'
    assert solve('98\n') == '1 B\n'
    assert solve('100\n') == '1 A\n'
    assert solve('30\n') == '1 B\n'
    assert solve('43\n') == '2 A\n'
    assert solve('85\n') == '0 A\n'
    assert solve('91\n') == '2 A\n'
    assert solve('50\n') == '1 B\n'
    assert solve('67\n') == '2 A\n'
    assert solve('95\n') == '2 A\n'
    assert solve('32\n') == '1 A\n'
    assert solve('60\n') == '1 A\n'
    assert solve('88\n') == '1 A\n'
    assert solve('36\n') == '1 A\n'
    assert solve('83\n') == '2 A\n'
    assert solve('42\n') == '1 B\n'
    assert solve('59\n') == '2 A\n'
    assert solve('76\n') == '1 A\n'
    assert solve('93\n') == '0 A\n'
    assert solve('52\n') == '1 A\n'
    print('OK')

if __name__ == '__main__':
    main()
