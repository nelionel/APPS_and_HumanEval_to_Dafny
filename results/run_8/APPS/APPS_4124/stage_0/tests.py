import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('test\nwest\n') == '2\n'
    assert solve('codeforces\nyes\n') == '9\n'
    assert solve('test\nyes\n') == '7\n'
    assert solve('b\nab\n') == '1\n'
    assert solve('z\nz\n') == '0\n'
    assert solve('abacabadabacaba\nabacabadacaba\n') == '18\n'
    assert solve('z\na\n') == '2\n'
    assert solve('ama\nsama\n') == '1\n'
    assert solve('aaabc\nbc\n') == '3\n'
    assert solve('lxuyspmieeuyxluv\ndfwxqvavzxctblaa\n') == '32\n'
    assert solve('ahmedaly\naly\n') == '5\n'
    assert solve('aa\na\n') == '1\n'
    assert solve('aa\nba\n') == '2\n'
    assert solve('cccba\nba\n') == '3\n'
    assert solve('a\nab\n') == '3\n'
    assert solve('dadc\ndddc\n') == '4\n'
    assert solve('aacaaab\nb\n') == '6\n'
    assert solve('dddc\ncdcde\n') == '9\n'
    assert solve('bbdab\ndab\n') == '2\n'
    assert solve('a\naa\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
