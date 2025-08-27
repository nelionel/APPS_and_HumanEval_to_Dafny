import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 2 3 1 6\n') == '2\n'
    assert solve('4 2 3 1 7\n') == '4\n'
    assert solve('1 2 3 2 6\n') == '13\n'
    assert solve('1 1 2 1 1\n') == '0\n'
    assert solve('1 0 1000 999 2000000000\n') == '1999999999000\n'
    assert solve('10 1 6 4 20\n') == '30\n'
    assert solve('10 3 6 5 30\n') == '117\n'
    assert solve('10 3 5 1 30\n') == '25\n'
    assert solve('10 32 312 72 1000\n') == '1287\n'
    assert solve('1 102 123 27 2321\n') == '2972\n'
    assert solve('2000000000 159 1000 870 2000000000\n') == '0\n'
    assert solve('200000000 794 1000 117 2000000000\n') == '2038505096\n'
    assert solve('20000000 280 1000 25 2000000000\n') == '2030769231\n'
    assert solve('1999999999 47 1000 527 2000000000\n') == '3\n'
    assert solve('19999 346 1000 141 2000000000\n') == '2328265426\n'
    assert solve('1 142 1000 673 2000000000\n') == '6116207948\n'
    assert solve('1 851 999 721 2000000000\n') == '7187050354\n'
    assert solve('1 504 998 900 2000000000\n') == '20367346924\n'
    assert solve('1 250 997 55 2000000000\n') == '2116772823\n'
    assert solve('1 2 3 2 2000000000\n') == '5999999995\n'
    print('OK')

if __name__ == '__main__':
    main()
