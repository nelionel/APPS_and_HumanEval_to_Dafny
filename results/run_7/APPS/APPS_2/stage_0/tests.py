import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n') == '1\n'
    assert solve('201\n') == '99\n'
    assert solve('4000\n') == '1000\n'
    assert solve('9\n') == '1\n'
    assert solve('10\n') == '10\n'
    assert solve('1\n') == '1\n'
    assert solve('100000000\n') == '100000000\n'
    assert solve('900000000\n') == '100000000\n'
    assert solve('999999999\n') == '1\n'
    assert solve('1000000000\n') == '1000000000\n'
    assert solve('9999999\n') == '1\n'
    assert solve('100000001\n') == '99999999\n'
    assert solve('3660\n') == '340\n'
    assert solve('21\n') == '9\n'
    assert solve('900000001\n') == '99999999\n'
    assert solve('62911\n') == '7089\n'
    assert solve('11\n') == '9\n'
    assert solve('940302010\n') == '59697990\n'
    assert solve('91\n') == '9\n'
    assert solve('101\n') == '99\n'
    print('OK')

if __name__ == '__main__':
    main()
