import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 3\n') == 'abca\n'
    assert solve('6 6\n') == 'abcdef\n'
    assert solve('5 2\n') == 'ababa\n'
    assert solve('3 2\n') == 'aba\n'
    assert solve('10 2\n') == 'ababababab\n'
    assert solve('26 13\n') == 'abcdefghijklmabcdefghijklm\n'
    assert solve('100 2\n') == 'abababababababababababababababababababababababababababababababababababababababababababababababababab\n'
    assert solve('100 10\n') == 'abcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghij\n'
    assert solve('3 3\n') == 'abc\n'
    assert solve('6 3\n') == 'abcabc\n'
    assert solve('10 3\n') == 'abcabcabca\n'
    assert solve('50 3\n') == 'abcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcab\n'
    assert solve('90 2\n') == 'ababababababababababababababababababababababababababababababababababababababababababababab\n'
    assert solve('6 2\n') == 'ababab\n'
    assert solve('99 3\n') == 'abcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabc\n'
    assert solve('4 2\n') == 'abab\n'
    assert solve('100 3\n') == 'abcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabca\n'
    assert solve('40 22\n') == 'abcdefghijklmnopqrstuvabcdefghijklmnopqr\n'
    assert solve('13 8\n') == 'abcdefghabcde\n'
    assert solve('16 15\n') == 'abcdefghijklmnoa\n'
    print('OK')

if __name__ == '__main__':
    main()
