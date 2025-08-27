import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('?aa?\nab\n') == 'baab\n'
    assert solve('??b?\nza\n') == 'azbz\n'
    assert solve('abcd\nabacaba\n') == 'abcd\n'
    assert solve('mqwstphetbfrsyxuzdww\nrutseqtsbh\n') == 'mqwstphetbfrsyxuzdww\n'
    assert solve('????????????????????\nxwkxsxlrre\n') == 'eekkllrrrrsswwxxxxxx\n'
    assert solve('fzjqgrgzzzghrwgwhfjq\nggwfrjzzqh\n') == 'fzjqgrgzzzghrwgwhfjq\n'
    assert solve('ng?\nvu\n') == 'ngz\n'
    assert solve('???\nb\n') == 'bbb\n'
    assert solve('??a?\na\n') == 'aaaa\n'
    assert solve('c?aa???a?cdcc??\nabcadbaccb\n') == 'cbaabbzazcdcczz\n'
    assert solve('cc?cdb?????b?cc?b?\ncabdacd\n') == 'ccacdbaaaddbdcczbz\n'
    assert solve('ccaaa?bc?baccbccccbca?cccab??aacccbaac?bccacc?accccaccbcbbcbc\ncbaaacccc\n') == 'ccaaaabcabaccbccccbcaacccabaaaacccbaaczbccacczaccccaccbcbbcbc\n'
    assert solve('aacaacbabc?bcca?ccca\nbc\n') == 'aacaacbabcbbccabccca\n'
    print('OK')

if __name__ == '__main__':
    main()
