import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 3\naaaaa\nacacaca\naabaa\nccacacc\ncaaac\n') == 'YES\nNO\nNO\n'
    assert solve('1 5\nacbacbacb\ncbacbacb\nacbacbac\naacbacbacb\nacbacbacbb\nacbaabacb\n') == 'NO\nNO\nNO\nNO\nYES\n'
    assert solve('0 0\n') == ''
    assert solve('5 4\nab\ncacab\ncbabc\nacc\ncacab\nabc\naa\nacbca\ncb\n') == 'YES\nYES\nNO\nYES\n'
    assert solve('9 9\ncaccbcacabccba\naacbcbcaabacbcbcba\nbabccaaacccacbb\ncaaabcaacbababbabbb\nabbaccacabacaaaa\nbccbccababcaacb\ncaacbcaacbababbabbb\nbcacababbbcaaca\nccbbcbababbccaab\nbbcbccababcaacb\naacccbabbacbabacaca\nbbcbcccbabcaacb\nacbacacbcacc\ncaaabcaaabacabbabbb\nabbbabaaaba\naacccbcaabacbcbcba\nabbaccacabbcaaaa\naaccbbcabbacbcbcba\n') == 'YES\nNO\nNO\nNO\nNO\nNO\nYES\nYES\nNO\n'
    assert solve('1 1\nbbbbbbbaaaabbbbbaabbbba\naaabbbabbbbbbbaabbabbbb\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
