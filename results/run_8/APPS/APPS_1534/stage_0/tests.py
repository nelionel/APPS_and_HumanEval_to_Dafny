import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('abba\n') == '4'
    assert solve('bab\n') == '2'
    assert solve('bbabbbaabbbb\n') == '9'
    assert solve('bbabbbbbaaba\n') == '10'
    assert solve('bbabbbababaa\n') == '9'
    assert solve('aabbaababbab\n') == '8'
    assert solve('a\n') == '1'
    assert solve('b\n') == '1'
    assert solve('ab\n') == '2'
    assert solve('ba\n') == '2'
    assert solve('bb\n') == '2'
    assert solve('aa\n') == '2'
    assert solve('babbbaab\n') == '6'
    assert solve('abaaaa\n') == '6'
    assert solve('aaa\n') == '3'
    print('OK')

if __name__ == '__main__':
    main()
