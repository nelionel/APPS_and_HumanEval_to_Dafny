import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\nabacaba\n') == 'YES\n2 3\n'
    assert solve('6\naabcfg\n') == 'NO\n'
    assert solve('12\nparapapapaaa\n') == 'YES\n1 2\n'
    assert solve('4\npara\n') == 'YES\n1 2\n'
    assert solve('5\nbadec\n') == 'YES\n1 2\n'
    assert solve('7\nbcbcbdc\n') == 'YES\n2 3\n'
    assert solve('7\nstoopid\n') == 'YES\n2 3\n'
    assert solve('2\nba\n') == 'YES\n1 2\n'
    assert solve('7\nbaaaccb\n') == 'YES\n1 2\n'
    assert solve('6\nbabcdc\n') == 'YES\n1 2\n'
    assert solve('3\nacb\n') == 'YES\n2 3\n'
    assert solve('3\nbac\n') == 'YES\n1 2\n'
    assert solve('2\naa\n') == 'NO\n'
    assert solve('7\nyxyzyyx\n') == 'YES\n1 2\n'
    assert solve('3\naba\n') == 'YES\n2 3\n'
    assert solve('3\naaa\n') == 'NO\n'
    assert solve('7\nbdadccd\n') == 'YES\n2 3\n'
    print('OK')

if __name__ == '__main__':
    main()
