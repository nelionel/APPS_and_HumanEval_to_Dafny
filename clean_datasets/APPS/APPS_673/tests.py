import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 3\n') == '6\n'
    assert solve('25 13\n') == '26\n'
    assert solve('26 13\n') == '39\n'
    assert solve('1 1\n') == '2\n'
    assert solve('8 8\n') == '16\n'
    assert solve('14 15\n') == '15\n'
    assert solve('197 894\n') == '894\n'
    assert solve('6058 8581\n') == '8581\n'
    assert solve('97259 41764\n') == '125292\n'
    assert solve('453145 333625\n') == '667250\n'
    assert solve('2233224 4394826\n') == '4394826\n'
    assert solve('76770926 13350712\n') == '80104272\n'
    assert solve('687355301 142098087\n') == '710490435\n'
    assert solve('1000000000 999999999\n') == '1999999998\n'
    assert solve('1000000000 1000000000\n') == '2000000000\n'
    assert solve('999999999 1000000000\n') == '1000000000\n'
    assert solve('1000000000 1\n') == '1000000001\n'
    assert solve('1000000000 2\n') == '1000000002\n'
    assert solve('999999999 1\n') == '1000000000\n'
    assert solve('100000000 1\n') == '100000001\n'
    print('OK')

if __name__ == '__main__':
    main()
