import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10\ncodeforces\n') == 'YES\nco\n'
    assert solve('5\naaaaa\n') == 'NO\n'
    assert solve('5\noomph\n') == 'YES\nom\n'
    assert solve('1\ng\n') == 'NO\n'
    assert solve('2\nab\n') == 'YES\nab\n'
    assert solve('3\naab\n') == 'YES\nab\n'
    assert solve('3\nabb\n') == 'YES\nab\n'
    assert solve('7\naaabaaa\n') == 'YES\nab\n'
    assert solve('9\naabbccaab\n') == 'YES\nab\n'
    assert solve('2\naz\n') == 'YES\naz\n'
    assert solve('7\nqaaqaaq\n') == 'YES\nqa\n'
    assert solve('4\naaba\n') == 'YES\nab\n'
    assert solve('6\nqaaaaa\n') == 'YES\nqa\n'
    assert solve('8\naaaabbba\n') == 'YES\nab\n'
    assert solve('2\nqa\n') == 'YES\nqa\n'
    assert solve('5\nabbbb\n') == 'YES\nab\n'
    assert solve('2\nss\n') == 'NO\n'
    assert solve('4\naabb\n') == 'YES\nab\n'
    assert solve('6\nbaaaaa\n') == 'YES\nba\n'
    assert solve('25\nbbaaaaabaaaabbabaaaababaa\n') == 'YES\nba\n'
    print('OK')

if __name__ == '__main__':
    main()
