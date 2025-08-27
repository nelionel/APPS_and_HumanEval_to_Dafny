import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1s 2s 3s\n') == '0\n'
    assert solve('9m 9m 9m\n') == '0\n'
    assert solve('3p 9m 2p\n') == '1\n'
    assert solve('8p 2s 9m\n') == '2\n'
    assert solve('5s 8m 5s\n') == '1\n'
    assert solve('9s 4s 3m\n') == '2\n'
    assert solve('4p 8m 9s\n') == '2\n'
    assert solve('8s 5s 7p\n') == '2\n'
    assert solve('4p 7p 2p\n') == '1\n'
    assert solve('3p 2p 3p\n') == '1\n'
    assert solve('5s 9p 5s\n') == '1\n'
    assert solve('9m 6s 1p\n') == '2\n'
    assert solve('4m 2p 8m\n') == '2\n'
    assert solve('8p 6s 4p\n') == '2\n'
    assert solve('9s 6m 7p\n') == '2\n'
    assert solve('4m 1p 3m\n') == '1\n'
    assert solve('8s 8m 1p\n') == '2\n'
    assert solve('5m 3p 8m\n') == '2\n'
    assert solve('9m 7p 4s\n') == '2\n'
    assert solve('4p 4s 2m\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
