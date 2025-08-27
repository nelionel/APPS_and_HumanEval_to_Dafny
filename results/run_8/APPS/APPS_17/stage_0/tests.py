import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10 5 3\n') == '3\n'
    assert solve('10 5 7\n') == '5\n'
    assert solve('10 5 12\n') == '3\n'
    assert solve('840585600 770678331 788528791\n') == '770678331\n'
    assert solve('25462281 23343504 8024619\n') == '8024619\n'
    assert solve('723717988 205757169 291917494\n') == '205757169\n'
    assert solve('27462087 20831796 15492397\n') == '15492397\n'
    assert solve('966696824 346707476 1196846860\n') == '116557440\n'
    assert solve('290274403 41153108 327683325\n') == '3744186\n'
    assert solve('170963478 151220598 222269210\n') == '99914866\n'
    assert solve('14264008 309456 11132789\n') == '309456\n'
    assert solve('886869816 281212106 52891064\n') == '52891064\n'
    assert solve('330543750 243917820 205522400\n') == '205522400\n'
    assert solve('457658451 18625039 157624558\n') == '18625039\n'
    assert solve('385908940 143313325 509731380\n') == '19490885\n'
    assert solve('241227633 220621961 10025257\n') == '10025257\n'
    assert solve('474139818 268918981 388282504\n') == '268918981\n'
    assert solve('25963410 3071034 820199\n') == '820199\n'
    assert solve('656346757 647995766 75748423\n') == '75748423\n'
    assert solve('588568132 411878522 521753621\n') == '411878522\n'
    print('OK')

if __name__ == '__main__':
    main()
