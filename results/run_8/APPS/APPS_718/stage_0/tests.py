import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('179\n') == '1\n'
    assert solve('-1\n') == '9\n'
    assert solve('18\n') == '10\n'
    assert solve('-410058385\n') == '1\n'
    assert solve('-586825624\n') == '1\n'
    assert solve('852318890\n') == '1\n'
    assert solve('919067153\n') == '5\n'
    assert solve('690422411\n') == '7\n'
    assert solve('-408490162\n') == '1\n'
    assert solve('-8\n') == '16\n'
    assert solve('-6\n') == '14\n'
    assert solve('-4\n') == '12\n'
    assert solve('-2\n') == '10\n'
    assert solve('0\n') == '8\n'
    assert solve('2\n') == '6\n'
    assert solve('4\n') == '4\n'
    assert solve('6\n') == '2\n'
    assert solve('8\n') == '10\n'
    assert solve('1000000000\n') == '8\n'
    assert solve('-1000000000\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
