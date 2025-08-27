import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('12345\n') == '71232'
    assert solve('13542\n') == '84443'
    assert solve('71232\n') == '10151'
    assert solve('11111\n') == '36551'
    assert solve('10000\n') == '00000'
    assert solve('99999\n') == '99999'
    assert solve('91537\n') == '27651'
    assert solve('70809\n') == '00000'
    assert solve('41675\n') == '61851'
    assert solve('32036\n') == '82432'
    print('OK')

if __name__ == '__main__':
    main()
