import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('bab\nbb\n') == '2\n1 0\n1 3\n'
    assert solve('bbbb\naaa\n') == '0\n'
    assert solve('aaaaaa\nbbbbbb\n') == '0\n'
    assert solve('aaaaaa\naaaabb\n') == '1\n0 4\n'
    assert solve('aaaaba\naaaaaa\n') == '2\n4 0\n1 10\n'
    assert solve('bbabba\nbbbbbb\n') == '3\n5 0\n1 2\n2 2\n'
    assert solve('bbabab\nbbbbbb\n') == '3\n4 0\n1 2\n3 2\n'
    assert solve('bbbbba\nbbbba\n') == '2\n5 0\n1 9\n'
    assert solve('aaaaba\naaabbb\n') == '2\n5 3\n0 4\n'
    assert solve('bbbbba\nbaaaba\n') == '3\n5 4\n0 6\n7 1\n'
    assert solve('baabab\nbbbbaa\n') == '3\n3 4\n6 1\n0 5\n'
    assert solve('abbbba\naaaaba\n') == '3\n6 5\n4 5\n1 0\n'
    assert solve('abbaa\nabbabb\n') == '3\n3 4\n3 1\n0 1\n'
    assert solve('baabab\nbbbabb\n') == '4\n4 4\n6 3\n1 5\n3 0\n'
    assert solve('baabaa\nbaabaa\n') == '4\n4 3\n1 3\n0 3\n4 2\n'
    assert solve('bbbbba\naaaaaa\n') == '1\n5 6\n'
    assert solve('aabaaa\nbbbbbb\n') == '2\n2 6\n7 2\n'
    assert solve('bbabba\naaaaaa\n') == '3\n5 6\n7 2\n2 8\n'
    assert solve('abbaba\nbbbbbb\n') == '3\n4 6\n7 1\n2 9\n'
    assert solve('bbbaa\naaaabb\n') == '1\n3 4\n'
    print('OK')

if __name__ == '__main__':
    main()
