import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\nnikoandsolstice\n') == 'nikoand...\n'
    assert solve('40\nferelibenterhominesidquodvoluntcredunt\n') == 'ferelibenterhominesidquodvoluntcredunt\n'
    assert solve('1\nz\n') == 'z\n'
    assert solve('2\nz\n') == 'z\n'
    assert solve('9\ncfmfbfbnyigsejhwuhs\n') == 'cfmfbfbny...\n'
    assert solve('35\npemetdsjkmxuadhyrsyngoawfywyylglksmprtues\n') == 'pemetdsjkmxuadhyrsyngoawfywyylglksm...\n'
    assert solve('26\newwcjswgwdeijtbfkrlojvygql\n') == 'ewwcjswgwdeijtbfkrlojvygql\n'
    assert solve('27\nohgmguyzmrwntvrxzzwxtxzlbuc\n') == 'ohgmguyzmrwntvrxzzwxtxzlbuc\n'
    assert solve('51\neelettrhmmoakwpdmfkrvyhtxxtxrxcdimffomblxtoicov\n') == 'eelettrhmmoakwpdmfkrvyhtxxtxrxcdimffomblxtoicov\n'
    assert solve('22\nvyfuehycdnzpmjojdak\n') == 'vyfuehycdnzpmjojdak\n'
    assert solve('58\nntjookqqxlqhygztwwkydziwrywekjrgtdlfcvqvwnumpqthroyibtduhlujdyzzpkngrpbzcjrywnlqceguwhljeknqlhcolfwc\n') == 'ntjookqqxlqhygztwwkydziwrywekjrgtdlfcvqvwnumpqthroyibtduhl...\n'
    assert solve('100\nvefcekrnrodmjprtifxrvjtjgzvuidhbtadwuqxctuwqfxhiuuupmsggdrmpswcqgsknljewluutuicilncjbkvubbyeyqhcicnq\n') == 'vefcekrnrodmjprtifxrvjtjgzvuidhbtadwuqxctuwqfxhiuuupmsggdrmpswcqgsknljewluutuicilncjbkvubbyeyqhcicnq\n'
    assert solve('28\ngfpzzusmkiinyvwjbgdpyihpbwlvb\n') == 'gfpzzusmkiinyvwjbgdpyihpbwlv...\n'
    assert solve('99\nlbyhybgfptdyuqnlszvxoggbjhrjopbevyrzytfhiabtoozntnxxcvmhckjlwxnzniwzzxzvmfiztyirssfeauzncyosgrmsgull\n') == 'lbyhybgfptdyuqnlszvxoggbjhrjopbevyrzytfhiabtoozntnxxcvmhckjlwxnzniwzzxzvmfiztyirssfeauzncyosgrmsgul...\n'
    assert solve('1\nfa\n') == 'f...\n'
    print('OK')

if __name__ == '__main__':
    main()
