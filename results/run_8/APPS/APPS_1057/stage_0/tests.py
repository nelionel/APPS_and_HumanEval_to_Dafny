import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\nabaa\n') == '6\n'
    assert solve('7\naacdeee\n') == '6'
    assert solve('2\naz\n') == '3'
    assert solve('4\nhack\n') == '3'
    assert solve('420\naaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaab\n') == '421'
    assert solve('3\nabc\n') == '3'
    assert solve('6\naaabab\n') == '5'
    assert solve('6\naabacc\n') == '5'
    assert solve('87\nabaaabaaabaaabaaabaaabaaabaaabaaabaaabaaabaaabaaabaaabaaabaaabaaabaaabaaabaaabaaabaaaba\n') == '4\n'
    assert solve('10\naaaabbbbaa\n') == '15\n'
    assert solve('15\naabbsorrybbabbb\n') == '6'
    assert solve('5\naaacc\n') == '6'
    assert solve('6\naaccaa\n') == '9\n'
    assert solve('30\nlolimaginethisasanofficialtest\n') == '3'
    assert solve('4\nabcd\n') == '3'
    assert solve('5\nabcbb\n') == '4'
    assert solve('7\nabcdaaa\n') == '8\n'
    assert solve('5\nabcde\n') == '3'
    assert solve('23\nedsrnbduwoeyeaymvuhsokk\n') == '4'
    assert solve('23\nszsqqwareupmhkxlqwdtgbn\n') == '3'
    print('OK')

if __name__ == '__main__':
    main()
