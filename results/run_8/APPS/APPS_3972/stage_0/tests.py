import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == '4\n'
    assert solve('654321\n') == '968545283\n'
    assert solve('1000000\n') == '267909856\n'
    assert solve('999745\n') == '371558098\n'
    assert solve('999880\n') == '488039603\n'
    assert solve('999999\n') == '373070711\n'
    assert solve('1\n') == '1\n'
    assert solve('14\n') == '156521\n'
    assert solve('22\n') == '35072458\n'
    assert solve('25002\n') == '261919868\n'
    assert solve('2956\n') == '531167668\n'
    assert solve('3\n') == '15\n'
    assert solve('380467\n') == '858853071\n'
    assert solve('407774\n') == '308265835\n'
    assert solve('52228\n') == '418193562\n'
    assert solve('68\n') == '594239438\n'
    assert solve('804783\n') == '464390031\n'
    assert solve('85984\n') == '375905327\n'
    assert solve('894324\n') == '774623738\n'
    assert solve('93\n') == '182981174\n'
    print('OK')

if __name__ == '__main__':
    main()
