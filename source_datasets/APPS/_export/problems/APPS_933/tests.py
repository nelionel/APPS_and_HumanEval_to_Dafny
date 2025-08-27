import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('helloo\n') == 'hello\n'
    assert solve('woooooow\n') == 'woow\n'
    assert solve('aabbaa\n') == 'aabaa\n'
    assert solve('yesssssss\n') == 'yess\n'
    assert solve('aabbaabbaabbaabbaabbaabbcccccc\n') == 'aabaabaabaabaabaabcc\n'
    assert solve('aaa\n') == 'aa\n'
    assert solve('abbbbbccbbbbbbbccccbbbbzbbbbbccbbbbbbbccccbbbbxybbbbbccbbbbbbbccccbbbb\n') == 'abbcbbcbbzbbcbbcbbxybbcbbcbb\n'
    assert solve('zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz\n') == 'zz\n'
    assert solve('aazzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzvv\n') == 'aazvv\n'
    assert solve('aabbccddaabbccddaabbccddaabbccddaaxaabbccddaabbccddaabbccddaabbccddaaxyaabbccddaabbccddaabbccddaabbccddaaxyzaabbccddaabbccddaabbccddaabbccddaaxyzqaabbccddaabbccddaabbccddaabbccddaaqwertyaabbccddaabbccddaabbccddaabbccddaa\n') == 'aabccdaabccdaabccdaabccdaaxaabccdaabccdaabccdaabccdaaxyaabccdaabccdaabccdaabccdaaxyzaabccdaabccdaabccdaabccdaaxyzqaabccdaabccdaabccdaabccdaaqwertyaabccdaabccdaabccdaabccdaa\n'
    assert solve('aaaaaaabbbbbbbbbbbbaaaaabbbbbbbbaaaaaaaaaabbbbbbbbbbbbaaaaaaaaaaabbbbbbbbaaaaaaabbbbbbbbbbbbaaaaabbbbbbbbaaaaaaaaaabbbbbbbbbbbbaaaaaaaaaaabbbbbbbbaaaaaaabbbbbbbbbbbbaaaaabbbbbbbbaaaaaaaaaabbbbbbbbbbbbaaaaaaaaaaabbbbbbbbaaaaaaabbbbbbbbbbbbaaaaabbbbbbbbaaaa\n') == 'aabaabaabaabaabaabaabaabaabaabaabaabaabaabaa\n'
    assert solve('aabbccddeeffgghh\n') == 'aabccdeefggh\n'
    assert solve('aabb\n') == 'aab\n'
    assert solve('zz\n') == 'zz\n'
    assert solve('wwwwwhaaaaaatiiiiisyyyyyyouuuuuurnnnnammmmmmme\n') == 'wwhaatiisyyouurnnamme\n'
    assert solve('x\n') == 'x\n'
    assert solve('xxxyyyzzz\n') == 'xxyzz\n'
    assert solve('aaaaxaaabxaabaxaabbxabaaxababxabbaxabbbxbaaaxbaabxbabaxbabbxbbaaxbbabxbbbaxbbbb\n') == 'aaxaabxaabaxaabxabaaxababxabbaxabbxbaaxbaabxbabaxbabbxbbaxbbabxbbaxbb\n'
    assert solve('xy\n') == 'xy\n'
    assert solve('xxy\n') == 'xxy\n'
    print('OK')

if __name__ == '__main__':
    main()
