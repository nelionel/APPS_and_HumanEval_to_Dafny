import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10\n') == 'Yes\n'
    assert solve('50\n') == 'No\n'
    assert solve('81\n') == 'Yes\n'
    assert solve('1\n') == 'Yes\n'
    assert solve('3\n') == 'Yes\n'
    assert solve('4\n') == 'Yes\n'
    assert solve('8\n') == 'Yes\n'
    assert solve('9\n') == 'Yes\n'
    assert solve('11\n') == 'No\n'
    assert solve('12\n') == 'Yes\n'
    assert solve('15\n') == 'Yes\n'
    assert solve('16\n') == 'Yes\n'
    assert solve('21\n') == 'Yes\n'
    assert solve('25\n') == 'Yes\n'
    assert solve('32\n') == 'Yes\n'
    assert solve('33\n') == 'No\n'
    assert solve('36\n') == 'Yes\n'
    assert solve('42\n') == 'Yes\n'
    assert solve('49\n') == 'Yes\n'
    assert solve('64\n') == 'Yes\n'
    print('OK')

if __name__ == '__main__':
    main()
