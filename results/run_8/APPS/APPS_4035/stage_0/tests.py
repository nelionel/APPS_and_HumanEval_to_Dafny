import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2\n') == '25\n'
    assert solve('8 10\n') == '100\n'
    assert solve('19 99\n') == '-1\n'
    assert solve('68 85\n') == '850\n'
    assert solve('24 30\n') == '300\n'
    assert solve('25 32\n') == '320\n'
    assert solve('27 34\n') == '340\n'
    assert solve('56 71\n') == '710\n'
    assert solve('58 72\n') == '725\n'
    assert solve('34 43\n') == '430\n'
    assert solve('26 32\n') == '325\n'
    assert solve('65 82\n') == '820\n'
    assert solve('32 40\n') == '400\n'
    assert solve('78 98\n') == '980\n'
    assert solve('72 91\n') == '910\n'
    assert solve('79 99\n') == '990\n'
    assert solve('80 100\n') == '1000\n'
    assert solve('35 44\n') == '440\n'
    assert solve('58 72\n') == '725\n'
    assert solve('52 66\n') == '660\n'
    print('OK')

if __name__ == '__main__':
    main()
