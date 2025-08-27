import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('131\n') == 'YES\n'
    assert solve('320\n') == 'NO\n'
    assert solve('2010200\n') == 'YES\n'
    assert solve('1\n') == 'YES\n'
    assert solve('1000000000\n') == 'YES\n'
    assert solve('999999999\n') == 'YES\n'
    assert solve('999999998\n') == 'NO\n'
    assert solve('102000\n') == 'NO\n'
    assert solve('210000000\n') == 'NO\n'
    assert solve('213443120\n') == 'YES\n'
    assert solve('99\n') == 'YES\n'
    assert solve('22002\n') == 'NO\n'
    assert solve('1010\n') == 'YES\n'
    assert solve('1201\n') == 'NO\n'
    assert solve('6460046\n') == 'NO\n'
    assert solve('503435\n') == 'NO\n'
    assert solve('21002\n') == 'NO\n'
    assert solve('101001\n') == 'NO\n'
    assert solve('200102\n') == 'NO\n'
    assert solve('20010002\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
