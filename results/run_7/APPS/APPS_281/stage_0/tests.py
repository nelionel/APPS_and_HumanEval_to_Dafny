import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 4\n') == '2\n'
    assert solve('0 10\n') == '0\n'
    assert solve('107 109\n') == '2\n'
    assert solve('10 13\n') == '6\n'
    assert solve('998244355 998244359\n') == '4\n'
    assert solve('999999999000000000 1000000000000000000\n') == '0\n'
    assert solve('2 3\n') == '3\n'
    assert solve('3 15\n') == '0\n'
    assert solve('24 26\n') == '0\n'
    assert solve('14 60\n') == '0\n'
    assert solve('11 79\n') == '0\n'
    assert solve('1230 1232\n') == '2\n'
    assert solve('2633 2634\n') == '4\n'
    assert solve('535 536\n') == '6\n'
    assert solve('344319135 396746843\n') == '0\n'
    assert solve('696667767 696667767\n') == '1\n'
    assert solve('419530302 610096911\n') == '0\n'
    assert solve('238965115 821731161\n') == '0\n'
    assert solve('414626436 728903812\n') == '0\n'
    assert solve('274410639 293308324\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
