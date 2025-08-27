import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3\n') == 'Yes\n'
    assert solve('3 2\n') == 'No\n'
    assert solve('1 1\n') == 'Yes\n'
    assert solve('22 22\n') == 'Yes\n'
    assert solve('75 75\n') == 'Yes\n'
    assert solve('26 26\n') == 'Yes\n'
    assert solve('45 45\n') == 'Yes\n'
    assert solve('72 72\n') == 'Yes\n'
    assert solve('81 69\n') == 'No\n'
    assert solve('29 15\n') == 'No\n'
    assert solve('2 0\n') == 'No\n'
    assert solve('25 6\n') == 'No\n'
    assert solve('84 20\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
