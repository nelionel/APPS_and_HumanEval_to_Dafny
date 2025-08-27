import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('aba\nbaobababbah\n') == '2\n'
    assert solve('mars\nsunvenusearthmarsjupitersaturnuranusneptune\n') == '0\n'
    assert solve('rry\nsorrymercuryismissedabove\n') == '3\n'
    assert solve('a\naaaaaaaaaaaaaa\n') == '13\n'
    assert solve('abcaba\nabcabaabcabaabcabaabcaba\n') == '13\n'
    assert solve('lol\nlol\n') == '0\n'
    assert solve('aaaaaaaaaaaa\naaaaaa\n') == '0\n'
    assert solve('a\na\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
