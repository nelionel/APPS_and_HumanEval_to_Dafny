import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('abbaa\n') == '5'
    assert solve('baaaa\n') == '4'
    assert solve('agaa\n') == '3'
    assert solve('aaaaabb\n') == '5'
    assert solve('aabaaaa\n') == '14'
    assert solve('krflnzhter\n') == '0'
    assert solve('baaahbbbba\n') == '7'
    assert solve('abnxabbaab\n') == '11'
    assert solve('babbbaaaaaabbbaabaaaaaoaabababaababaaaaababaaaaaaabbbbbbaaapaabaaabaaababaaaabaaaabaaaaababaaaabaaab\n') == '813881762'
    assert solve('amaabbbbxaabbbabaabaabbaaabaaaaabibbabaabaaabaabcaaxabablbbbbmbbbaaaaaabbaabbbaaabaaaababaababbabbbb\n') == '98718509'
    assert solve('babbabaabbbbabwbvbhbbbaaabbabbbbbbbkabbbbabaaabbbbbbajabbaaabazbbbzbalbabbwbbaabbabacabdbabbbfaaabbb\n') == '42467327'
    assert solve('ababavvvv\n') == '7'
    print('OK')

if __name__ == '__main__':
    main()
