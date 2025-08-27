import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('aaabacaa\n2\na\naa\n') == '5\n'
    assert solve('aaabacaa\n4\na\na\na\nb\n') == '33\n'
    assert solve('abacabadabacaba\n22\na\nb\nc\nd\naba\naca\nabacabadabacaba\naa\ndab\nac\nca\nba\nab\nad\nda\nabacaba\nabacaba\nabacabad\nabacabad\ndabacaba\ndabacaba\nabacabadabacabaa\n') == '108\n'
    assert solve('aa\n7\na\naa\naaa\naaaa\naaaaa\naaaaaa\naaaaaaa\n') == '1\n'
    assert solve('abababa\n2\nabab\nabab\n') == '0\n'
    assert solve('aaaa\n1\naa\n') == '1\n'
    assert solve('aaaaa\n1\naaa\n') == '0\n'
    assert solve('bflrqjofvczihn\n2\nbflrqjo\nfvczihn\n') == '1\n'
    assert solve('hbyyyzbyzbyyya\n2\na\ngjdmoqcpucufi\n') == '0\n'
    assert solve('aaiiacaaw\n2\nw\ndeaataaa\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
