import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 5\n') == '3\n'
    assert solve('6 3\n') == '1\n'
    assert solve('1000000009 1000000008\n') == '1000000008\n'
    assert solve('1000000007 1000000006\n') == '1000000006\n'
    assert solve('2000000018 2000000017\n') == '1000000009\n'
    assert solve('1000000000000 1\n') == '1\n'
    assert solve('1000000000000 1000000000000\n') == '1\n'
    assert solve('1 1000000000000\n') == '1000000000000\n'
    assert solve('100000000000 100000000000\n') == '1\n'
    assert solve('1 100000000000\n') == '100000000000\n'
    assert solve('100000000000 1\n') == '1\n'
    assert solve('1000000009 1000000000000\n') == '999992008\n'
    assert solve('1000000000000 1000000007\n') == '4\n'
    assert solve('124556361363 136616361\n') == '1617\n'
    assert solve('153136316 5153643\n') == '1288412\n'
    assert solve('15316888 315347573\n') == '59298\n'
    assert solve('153907320131 11351356\n') == '16996\n'
    assert solve('3 135415909531\n') == '45138636511\n'
    assert solve('1 157831805135\n') == '157831805135\n'
    assert solve('1000000009 1000000010\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
