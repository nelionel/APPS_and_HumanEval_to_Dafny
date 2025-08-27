import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\nabac\n3\n2 1 0\nabc\n1\n0\nabba\n3\n1 0 1\necoosdcefr\n10\n38 13 24 14 11 5 3 24 17 0\n') == 'aac\nc\naba\ncodeforces\n'
    assert solve('1\nabac\n3\n2 1 0\n') == 'aac\n'
    assert solve('1\ncbba\n2\n0 0\n') == 'bb\n'
    assert solve('1\nzbb\n2\n0 0\n') == 'bb\n'
    assert solve('2\naccccccc\n1\n0\naaaaac\n3\n0 0 0\n') == 'c\naaa\n'
    assert solve('1\naaad\n3\n0 0 0\n') == 'aaa\n'
    assert solve('1\naaabb\n3\n0 0 0\n') == 'aaa\n'
    assert solve('1\nybb\n2\n0 0\n') == 'bb\n'
    assert solve('1\naccd\n2\n0 0\n') == 'cc\n'
    assert solve('1\naaaax\n4\n0 0 0 0\n') == 'aaaa\n'
    assert solve('1\naba\n2\n0 0\n') == 'aa\n'
    assert solve('3\nybb\n2\n0 0\nzbb\n2\n0 0\nzyybb\n2\n0 0\n') == 'bb\nbb\nyy\n'
    assert solve('1\naaabbc\n4\n3 2 1 0\n') == 'aaac\n'
    assert solve('4\nybb\n2\n0 0\nzbb\n2\n0 0\nzyybb\n2\n0 0\naabb\n3\n0 0 3\n') == 'bb\nbb\nyy\nbba\n'
    assert solve('1\nabbc\n3\n0 2 0\n') == 'bab\n'
    assert solve('1\naaab\n3\n0 0 0\n') == 'aaa\n'
    assert solve('1\naaax\n3\n0 0 0\n') == 'aaa\n'
    assert solve('1\nycc\n2\n0 0\n') == 'cc\n'
    assert solve('1\naaabcc\n5\n0 0 3 5 7\n') == 'ccaaa\n'
    assert solve('7\nycc\n2\n0 0\nzcc\n2\n0 0\nacc\n2\n0 0\nbcc\n2\n0 0\nabbc\n3\n0 0 3\nabbcc\n3\n0 0 3\nabac\n3\n2 1 0\n') == 'cc\ncc\ncc\ncc\nbba\nccb\naac\n'
    print('OK')

if __name__ == '__main__':
    main()
