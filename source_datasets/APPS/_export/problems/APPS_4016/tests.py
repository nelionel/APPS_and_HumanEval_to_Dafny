import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 4\naba\n') == 'ababababa\n'
    assert solve('3 2\ncat\n') == 'catcat\n'
    assert solve('1 1\na\n') == 'a\n'
    assert solve('1 50\nq\n') == 'qqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqq\n'
    assert solve('20 3\nsfrpmsfrpmsfrpmsfrpm\n') == 'sfrpmsfrpmsfrpmsfrpmsfrpmsfrpm\n'
    assert solve('47 1\njjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjj\n') == 'jjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjj\n'
    assert solve('25 24\nkyzdckyzdckyzdckyzdckyzdc\n') == 'kyzdckyzdckyzdckyzdckyzdckyzdckyzdckyzdckyzdckyzdckyzdckyzdckyzdckyzdckyzdckyzdckyzdckyzdckyzdckyzdckyzdckyzdckyzdckyzdckyzdckyzdckyzdckyzdc\n'
    assert solve('4 25\nlclc\n') == 'lclclclclclclclclclclclclclclclclclclclclclclclclclc\n'
    assert solve('5 34\nabcab\n') == 'abcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcab\n'
    assert solve('8 3\nabcaabca\n') == 'abcaabcaabcaabca\n'
    assert solve('4 4\naaaa\n') == 'aaaaaaa\n'
    assert solve('9 2\ncccababbc\n') == 'cccababbcccababbc\n'
    assert solve('3 6\naaa\n') == 'aaaaaaaa\n'
    assert solve('3 5\naaa\n') == 'aaaaaaa\n'
    assert solve('24 20\nbaacaabccacbcbccccbbcabb\n') == 'baacaabccacbcbccccbbcabbaacaabccacbcbccccbbcabbaacaabccacbcbccccbbcabbaacaabccacbcbccccbbcabbaacaabccacbcbccccbbcabbaacaabccacbcbccccbbcabbaacaabccacbcbccccbbcabbaacaabccacbcbccccbbcabbaacaabccacbcbccccbbcabbaacaabccacbcbccccbbcabbaacaabccacbcbccccbbcabbaacaabccacbcbccccbbcabbaacaabccacbcbccccbbcabbaacaabccacbcbccccbbcabbaacaabccacbcbccccbbcabbaacaabccacbcbccccbbcabbaacaabccacbcbccccbbcabbaacaabccacbcbccccbbcabbaacaabccacbcbccccbbcabbaacaabccacbcbccccbbcabb\n'
    assert solve('6 2\nabcaba\n') == 'abcababcaba\n'
    assert solve('6 3\naabbaa\n') == 'aabbaabbaabbaa\n'
    assert solve('6 3\nabaaba\n') == 'abaabaabaaba\n'
    assert solve('3 4\naaa\n') == 'aaaaaa\n'
    assert solve('4 3\nabaa\n') == 'abaabaabaa\n'
    print('OK')

if __name__ == '__main__':
    main()
