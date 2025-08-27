import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('^ >\n1\n') == 'cw\n'
    assert solve('< ^\n3\n') == 'ccw\n'
    assert solve('^ v\n6\n') == 'undefined\n'
    assert solve('^ >\n999999999\n') == 'ccw\n'
    assert solve('> v\n1\n') == 'cw\n'
    assert solve('v <\n1\n') == 'cw\n'
    assert solve('< ^\n1\n') == 'cw\n'
    assert solve('v <\n422435957\n') == 'cw\n'
    assert solve('v >\n139018901\n') == 'ccw\n'
    assert solve('v ^\n571728018\n') == 'undefined\n'
    assert solve('^ ^\n0\n') == 'undefined\n'
    assert solve('< >\n2\n') == 'undefined\n'
    assert solve('> >\n1000000000\n') == 'undefined\n'
    assert solve('v v\n8\n') == 'undefined\n'
    assert solve('< <\n1568\n') == 'undefined\n'
    assert solve('^ v\n2\n') == 'undefined\n'
    assert solve('^ <\n1\n') == 'ccw\n'
    assert solve('< v\n1\n') == 'ccw\n'
    assert solve('v >\n1\n') == 'ccw\n'
    assert solve('> ^\n1\n') == 'ccw\n'
    print('OK')

if __name__ == '__main__':
    main()
