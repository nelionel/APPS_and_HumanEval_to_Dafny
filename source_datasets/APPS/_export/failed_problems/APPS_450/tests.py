import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 0\n') == '1\n'
    assert solve('2 1\n') == '0\n'
    assert solve('3 2\n') == '4\n'
    assert solve('4 1\n') == '6\n'
    assert solve('7 4\n') == '328\n'
    assert solve('7 7\n') == '0\n'
    assert solve('8 4\n') == '2658\n'
    assert solve('8 5\n') == '688\n'
    assert solve('10 3\n') == '614420\n'
    assert solve('20 0\n') == '111008677\n'
    assert solve('100 99\n') == '2450\n'
    assert solve('13 13\n') == '0\n'
    assert solve('100 100\n') == '1\n'
    assert solve('1000 0\n') == '845393494\n'
    assert solve('1000 1\n') == '418947603\n'
    assert solve('1000 2\n') == '819706485\n'
    assert solve('1000 10\n') == '305545369\n'
    assert solve('1000 99\n') == '115316732\n'
    assert solve('1000 500\n') == '979041279\n'
    assert solve('1000 700\n') == '642759746\n'
    print('OK')

if __name__ == '__main__':
    main()
