import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n2 3 4\n*aba\na*ab\nba*b\nabb*\n') == '1\n4 1\n'
    assert solve('4\n2 3 4\n*abc\na*ab\nba*b\ncbb*\n') == '-1\n'
    assert solve('3\n1 2 3\n*aa\na*a\naa*\n') == '0\n'
    assert solve('10\n9 8 6\n*abbbababb\na*babbaaaa\nbb*bbaabab\nbab*bbbaab\nbbbb*baaab\nababb*baaa\nbaabab*bba\naabaaab*ab\nbaaaaaba*a\nbabbbaaba*\n') == '3\n8 2\n9 1\n6 3\n'
    assert solve('10\n3 9 5\n*aabbbaaaa\na*abbaaaaa\naa*baaaabb\nbbb*bbbaba\nbbab*babaa\nbaabb*bbab\naaabab*aaa\naaaabba*ab\naabbaaaa*b\naabaababb*\n') == '2\n5 2\n9 1\n'
    assert solve('10\n6 5 10\n*aababbbab\na*bbbbaaaa\nab*aaaabaa\nbba*abbbaa\nabaa*ababa\nbbaba*babb\nbaabbb*bbb\nbabbaab*bb\naaaabbbb*b\nbaaaabbbb*\n') == '3\n10 2\n6 1\n5 3\n'
    assert solve('10\n1 7 8\n*bbbcbcacb\nb*bcbbbcac\nbb*baccbcb\nbcb*caaaba\ncbac*bbbcc\nbbcab*abaa\ncbcaba*cca\nacbabbc*ca\ncacbcacc*b\nbcbacaaab*\n') == '3\n7 6\n8 3\n6 2\n'
    assert solve('10\n7 3 2\n*ccbaaacca\nc*cababaaa\ncc*aaacaba\nbaa*ccbcbc\nabac*bcacb\naaacb*bacb\nabcbcb*bac\ncaacaab*aa\ncabbccaa*c\naaacbbcac*\n') == '3\n7 5\n5 9\n9 1\n'
    assert solve('10\n6 9 5\n*cabaccbbc\nc*bcccbcac\nab*bacaaca\nbcb*caccba\nacac*caccb\ncccac*ccac\ncbacac*ccb\nbcacccc*cb\nbacbcacc*a\nccaabcbba*\n') == '3\n5 3\n6 1\n9 2\n'
    assert solve('10\n1 4 7\n*cbcbbaacd\nc*bbcaaddd\nbb*ababdcc\ncba*aabcdb\nbcba*cdaac\nbaaac*caab\naabbdc*cab\naddcaac*bb\ncdcdaaab*b\nddcbcbbbb*\n') == '3\n4 3\n7 4\n4 2\n'
    assert solve('7\n1 3 7\n*acaabc\na*abdda\nca*bcad\nabb*dcb\nadcd*bd\nbdacb*a\ncadbda*\n') == '10\n3 5\n7 2\n2 3\n1 7\n5 2\n3 6\n2 1\n7 4\n4 2\n6 3\n'
    assert solve('8\n8 5 6\n*ccbdcad\nc*dbbbdb\ncd*dddad\nbbd*baba\ndbdb*cbd\ncbdac*cc\nadabbc*a\ndbdadca*\n') == '10\n6 3\n8 1\n3 4\n5 7\n4 6\n1 3\n6 4\n4 8\n7 2\n8 1\n'
    assert solve('7\n6 1 5\n*aaadcb\na*bcdad\nab*bbcb\nacb*dac\nddbd*ac\ncacaa*c\nbdbccc*\n') == '10\n5 7\n7 4\n4 2\n6 5\n2 7\n1 6\n6 3\n7 1\n5 6\n6 2\n'
    assert solve('7\n4 7 6\n*ddccad\nd*bdaac\ndb*babb\ncdb*dbb\ncaad*cd\naabbc*d\ndcbbdd*\n') == '10\n4 2\n6 5\n2 4\n7 6\n4 1\n5 3\n6 7\n7 5\n5 4\n4 2\n'
    assert solve('8\n2 3 7\n*adccddd\na*aadaab\nda*dccab\ncad*badb\ncdcb*ccc\ndacac*db\ndaadcd*c\ndbbbcbc*\n') == '12\n2 4\n7 1\n1 8\n4 5\n3 6\n8 7\n5 2\n7 3\n6 4\n2 5\n4 1\n5 2\n'
    assert solve('7\n7 5 3\n*abaaad\na*bbacd\nbb*dccc\nabd*bdb\naacb*ab\naccda*b\nddcbbb*\n') == '11\n3 2\n2 4\n7 6\n4 1\n1 2\n5 3\n6 7\n3 4\n2 3\n7 1\n4 2\n'
    assert solve('9\n7 8 9\n*addcbaba\na*dbbbbbb\ndd*cccbdc\ndbc*ccccc\ncbcc*abdb\nbbcca*cbd\nabbcbc*bb\nbbdcdbb*c\nabccbdbc*\n') == '10\n7 4\n9 3\n3 5\n5 1\n8 3\n3 2\n1 8\n8 7\n7 3\n4 1\n'
    assert solve('7\n7 3 2\n*cbbdcd\nc*acacc\nba*aaca\nbca*bab\ndaab*cd\ncccac*b\ndcabdb*\n') == '10\n3 6\n6 5\n7 3\n3 4\n5 6\n2 3\n3 7\n4 1\n7 2\n6 3\n'
    assert solve('7\n4 5 6\n*bbcdad\nb*baaab\nbb*bacb\ncab*ccd\ndaac*da\naaccd*d\ndbbdad*\n') == '11\n4 7\n7 1\n5 2\n2 4\n6 3\n1 2\n3 5\n5 7\n4 3\n2 1\n7 2\n'
    assert solve('6\n5 3 2\n*dddbd\nd*accb\nda*dcb\ndcd*cd\nbccc*d\ndbbdd*\n') == '10\n2 4\n5 6\n3 1\n4 3\n6 5\n3 6\n1 2\n5 1\n6 4\n4 3\n'
    print('OK')

if __name__ == '__main__':
    main()
