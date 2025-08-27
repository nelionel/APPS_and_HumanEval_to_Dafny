import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 2 2 1 2\n') == '120\n'
    assert solve('8\n1 2 2 1 2 1 1 2\n') == '16800\n'
    assert solve('1\n2\n') == '1\n'
    assert solve('1\n1\n') == '1\n'
    assert solve('2\n2 2\n') == '2\n'
    assert solve('2\n1 2\n') == '2\n'
    assert solve('2\n1 1\n') == '2\n'
    assert solve('10\n2 2 2 2 2 2 1 2 1 1\n') == '2419200\n'
    assert solve('10\n2 1 1 2 1 2 1 2 2 1\n') == '786240\n'
    assert solve('10\n1 1 1 1 1 1 1 1 1 1\n') == '9496\n'
    assert solve('10\n1 1 1 1 2 1 1 1 1 1\n') == '26200\n'
    assert solve('10\n2 1 2 2 2 2 2 2 2 2\n') == '3628800\n'
    assert solve('10\n2 2 2 2 2 2 2 2 2 2\n') == '3628800\n'
    assert solve('10\n1 1 1 1 1 2 1 1 2 1\n') == '68760\n'
    assert solve('9\n1 1 1 2 2 1 1 1 1\n') == '16704\n'
    assert solve('100\n2 2 2 2 1 1 2 2 1 2 2 1 1 2 2 2 2 2 2 1 1 2 2 2 2 1 2 1 1 2 2 1 2 2 1 2 2 2 2 2 2 1 2 2 2 2 2 1 2 1 2 2 2 2 2 2 2 2 1 2 2 2 2 2 1 2 1 1 2 1 1 2 2 2 2 1 2 1 1 2 2 2 2 2 2 2 2 2 2 2 2 2 1 2 2 1 2 2 2 2\n') == '834603967\n'
    assert solve('200\n1 2 1 1 2 2 1 1 1 1 1 1 2 1 2 2 2 2 2 1 2 2 1 1 2 2 2 2 2 1 2 1 1 2 2 2 1 2 2 2 1 1 2 2 2 1 2 2 1 2 1 2 2 1 2 2 2 2 2 1 2 2 1 2 1 1 2 2 2 2 2 2 2 1 2 2 2 1 1 2 2 2 2 1 1 2 2 1 1 1 2 2 1 1 2 2 1 1 2 2 2 1 2 2 2 1 2 1 2 2 2 2 2 2 2 1 1 1 2 2 2 2 2 2 2 2 1 1 2 2 2 2 2 1 2 1 2 1 1 1 2 2 2 1 2 1 2 2 1 2 2 1 2 1 2 1 1 2 2 1 2 2 1 2 1 1 2 1 1 2 2 2 2 1 2 1 1 1 1 1 1 1 1 2 1 2 1 1 2 1 2 1 2 2 1 2 1 1 1 2\n') == '83780780\n'
    print('OK')

if __name__ == '__main__':
    main()
