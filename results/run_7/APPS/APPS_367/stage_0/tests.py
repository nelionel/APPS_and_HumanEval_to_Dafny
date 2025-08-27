import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('aabc\n') == 'abba\n'
    assert solve('aabcd\n') == 'abcba\n'
    assert solve('u\n') == 'u\n'
    assert solve('ttttt\n') == 'ttttt\n'
    assert solve('xxxvvvxxvv\n') == 'vvvxxxxvvv\n'
    assert solve('wrwrwfrrfrffrrwwwffffwrfrrwfrrfrwwfwfrwfwfwffwrrwfrrrwwwfrrrwfrrfwrwwrwrrrffffwrrrwrwfffwrffrwwwrwww\n') == 'fffffffffffffffrrrrrrrrrrrrrrrrrrwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwrrrrrrrrrrrrrrrrrrfffffffffffffff\n'
    assert solve('aabbcccdd\n') == 'abcdcdcba\n'
    assert solve('baaab\n') == 'ababa\n'
    assert solve('aaabbbhhlhlugkjgckj\n') == 'aabbghjklclkjhgbbaa\n'
    assert solve('aabcc\n') == 'acbca\n'
    assert solve('bbbcccddd\n') == 'bbcdcdcbb\n'
    assert solve('zzzozzozozozoza\n') == 'aoozzzzozzzzooa\n'
    assert solve('aaabb\n') == 'ababa\n'
    assert solve('zza\n') == 'zaz\n'
    assert solve('azzzbbb\n') == 'abzbzba\n'
    assert solve('bbaaccddc\n') == 'abcdcdcba\n'
    assert solve('aaabbbccc\n') == 'aabcbcbaa\n'
    assert solve('aaaaabbccdd\n') == 'aabcdadcbaa\n'
    assert solve('aaabbbcccdd\n') == 'aabcdbdcbaa\n'
    assert solve('aaaabbcccccdd\n') == 'aabccdcdccbaa\n'
    print('OK')

if __name__ == '__main__':
    main()
