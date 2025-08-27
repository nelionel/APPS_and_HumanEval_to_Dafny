import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 1\n') == '10 10\n'
    assert solve('3 2\n') == '1 1\n'
    assert solve('6 3\n') == '3 6\n'
    assert solve('5 3\n') == '2 3\n'
    assert solve('10 2\n') == '20 36\n'
    assert solve('10 6\n') == '4 10\n'
    assert solve('1000000000 1\n') == '499999999500000000 499999999500000000\n'
    assert solve('5000000 12\n') == '1041664166668 12499942500066\n'
    assert solve('1833 195\n') == '7722 1342341\n'
    assert solve('1000000000 1000000000\n') == '0 0\n'
    assert solve('1000000000 1000000\n') == '499500000000 499000500499500000\n'
    assert solve('1000000000 32170\n') == '15541930838100 499967831017438365\n'
    assert solve('1000000 1000\n') == '499500000 499000999500\n'
    assert solve('1234 1123\n') == '111 6216\n'
    assert solve('599222887 298488\n') == '601178656545 179355218158217800\n'
    assert solve('999999999 500000000\n') == '499999999 124999999750000000\n'
    assert solve('1000000000 384842119\n') == '845473643 189209609585784021\n'
    assert solve('1000000000 384842119\n') == '845473643 189209609585784021\n'
    assert solve('1000000000 2\n') == '249999999500000000 499999998500000001\n'
    assert solve('1000000000 999999999\n') == '1 1\n'
    print('OK')

if __name__ == '__main__':
    main()
