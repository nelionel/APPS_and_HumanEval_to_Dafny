import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('abrakadabrabrakadabra\n') == 'YES\nabrakadabra\n'
    assert solve('acacacaca\n') == 'YES\nacaca\n'
    assert solve('abcabc\n') == 'NO\n'
    assert solve('abababab\n') == 'YES\nababab\n'
    assert solve('tatbt\n') == 'NO\n'
    assert solve('aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n') == 'YES\naaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n'
    assert solve('r\n') == 'NO\n'
    assert solve('zaz\n') == 'NO\n'
    assert solve('zaza\n') == 'NO\n'
    assert solve('gg\n') == 'NO\n'
    assert solve('gagaga\n') == 'YES\ngaga\n'
    assert solve('hhhh\n') == 'YES\nhhh\n'
    assert solve('sssss\n') == 'YES\nsss\n'
    assert solve('nxnxnx\n') == 'YES\nnxnx\n'
    assert solve('vygvygv\n') == 'YES\nvygv\n'
    assert solve('rlrlrlrl\n') == 'YES\nrlrlrl\n'
    assert solve('zyzyzyzyz\n') == 'YES\nzyzyz\n'
    assert solve('jjjjjjjjjj\n') == 'YES\njjjjjj\n'
    assert solve('kkhuskkhusk\n') == 'YES\nkkhusk\n'
    assert solve('gzgzgzgzgzgz\n') == 'YES\ngzgzgzgz\n'
    print('OK')

if __name__ == '__main__':
    main()
