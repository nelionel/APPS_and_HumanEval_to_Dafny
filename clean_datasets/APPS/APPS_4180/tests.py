import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1900\n') == '100\n'
    assert solve('3000\n') == '0\n'
    assert solve('1\n') == '999\n'
    assert solve('999\n') == '1\n'
    assert solve('1001\n') == '999\n'
    assert solve('1000\n') == '0\n'
    assert solve('10000\n') == '0\n'
    assert solve('522\n') == '478\n'
    assert solve('4575\n') == '425\n'
    assert solve('6426\n') == '574\n'
    assert solve('9445\n') == '555\n'
    assert solve('8772\n') == '228\n'
    assert solve('81\n') == '919\n'
    assert solve('3447\n') == '553\n'
    assert solve('629\n') == '371\n'
    assert solve('3497\n') == '503\n'
    assert solve('7202\n') == '798\n'
    print('OK')

if __name__ == '__main__':
    main()
