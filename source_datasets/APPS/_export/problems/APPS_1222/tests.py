import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('15\n') == '23\n'
    assert solve('1\n') == '1\n'
    assert solve('13\n') == '21\n'
    assert solve('100000\n') == '3234566667\n'
    assert solve('6\n') == '6\n'
    assert solve('7\n') == '7\n'
    assert solve('22\n') == '54\n'
    assert solve('20\n') == '44\n'
    assert solve('87\n') == '677\n'
    assert solve('60\n') == '344\n'
    assert solve('229\n') == '5566\n'
    assert solve('111\n') == '1000\n'
    assert solve('360\n') == '11232\n'
    assert solve('593\n') == '44555\n'
    assert solve('2412\n') == '777667\n'
    assert solve('2158\n') == '665555\n'
    assert solve('4556\n') == '3456543\n'
    assert solve('2927\n') == '1111000\n'
    assert solve('19582\n') == '67898887\n'
    assert solve('19612\n') == '76543233\n'
    print('OK')

if __name__ == '__main__':
    main()
