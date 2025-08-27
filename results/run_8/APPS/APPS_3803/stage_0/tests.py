import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 2 1\n1 100 1\n1 100 100\n') == '99\n'
    assert solve('100 100 100\n1 1 1\n1 1 1\n') == '0\n'
    assert solve('50 80 92\n41 51 56\n75 93 12\n') == '0\n'
    assert solve('76 63 14\n89 87 35\n20 15 56\n') == '915\n'
    assert solve('12 59 66\n43 15 16\n12 18 66\n') == '0\n'
    assert solve('51 89 97\n18 25 63\n22 91 74\n') == '0\n'
    assert solve('72 16 49\n5 21 84\n48 51 88\n') == '3519\n'
    assert solve('74 89 5\n32 76 99\n62 95 36\n') == '3529\n'
    assert solve('39 49 78\n14 70 41\n3 33 23\n') == '0\n'
    assert solve('11 82 51\n90 84 72\n98 98 43\n') == '1376\n'
    assert solve('65 6 5\n70 78 51\n88 55 78\n') == '7027\n'
    assert solve('14 61 87\n11 78 14\n5 84 92\n') == '0\n'
    assert solve('1 28 47\n31 60 38\n14 51 77\n') == '1562\n'
    assert solve('99 32 20\n89 72 74\n1 100 39\n') == '5478\n'
    assert solve('1 10 29\n1 1 43\n1 1 100\n') == '34\n'
    assert solve('1 1 100\n1 1 1\n100 1 100\n') == '1\n'
    assert solve('79 1 1\n1 1 10\n1 1 100\n') == '10\n'
    assert solve('10 10 100\n1 100 100\n10 100 90\n') == '9100\n'
    assert solve('10 10 100\n1 10 1\n1 1 100\n') == '0\n'
    assert solve('1 100 1\n1 1 1\n1 1 1\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
