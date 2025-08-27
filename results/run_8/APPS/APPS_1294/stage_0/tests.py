import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\na\nzzaaz\nccff\ncbddbb\n') == 'a\nz\n\nbc\n'
    assert solve('2\nduyduyduy\ndduuyyyu\n') == 'duy\nuy\n'
    assert solve('1\nartijakls\n') == 'aijklrst\n'
    assert solve('1\nsrijande\n') == 'adeijnrs\n'
    assert solve('1\namr\n') == 'amr\n'
    assert solve('1\namraa\n') == 'amr\n'
    assert solve('1\namra\n') == 'amr\n'
    assert solve('1\namrb\n') == 'abmr\n'
    assert solve('1\namrdd\n') == 'amr\n'
    assert solve('1\nlksjnksjfksjfksjfksjnfksjfsksjdf\n') == 'dfjklns\n'
    assert solve('1\ndeep\n') == 'dp\n'
    assert solve('1\nacvvrfgefgtwbqzlkgitengq\n') == 'abcefgiklnqrtwz\n'
    assert solve('1\nammr\n') == 'ar\n'
    assert solve('1\nammsdsdadasdsadsadassadsadasdsadsadr\n') == 'adrs\n'
    assert solve('1\nammsdsdadasdsadssadassadsadasdsadsadr\n') == 'adrs\n'
    assert solve('1\naababbaaamr\n') == 'abmr\n'
    assert solve('1\naabambaaamr\n') == 'abmr\n'
    assert solve('1\naabambaarmr\n') == 'abmr\n'
    assert solve('1\nqw\n') == 'qw\n'
    assert solve('1\naacd\n') == 'cd\n'
    print('OK')

if __name__ == '__main__':
    main()
