import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 3\narc\nrac\n') == 'YES\n'
    assert solve('3 7\natcoder\nregular\ncontest\n') == 'NO\n'
    assert solve('12 12\nbimonigaloaf\nfaurwlkbleht\ndexwimqxzxbb\nlxdgyoifcxid\nydxiliocfdgx\nnfoabgilamoi\nibxbdqmzxxwe\npqirylfrcrnf\nwtehfkllbura\nyfrnpflcrirq\nwvcclwgiubrk\nlkbrwgwuiccv\n') == 'YES\n'
    assert solve('3 3\ndhh\ndgz\ndzg\n') == 'YES\n'
    assert solve('5 11\nsspwwapfvaf\nsuohjxksddo\nuskjhdoodxs\nnrqbphlclev\nrnlpbeqvlhc\n') == 'YES\n'
    assert solve('8 8\naabbbbbb\nababbbbb\nbababbbb\nbbababbb\nbbbaabbb\nbbbbbaab\nbbbbbaba\nbbbbbbaa\n') == 'NO\n'
    assert solve('10 10\nbmfaibabjh\nbguzmrilkm\nquouzrxzvy\nyzrvuomxuq\nypowxlsbnq\nkbmsmupube\nhibjmfbaab\nmmrkgulimb\nqxlnpobswy\nemubbmupsk\n') == 'NO\n'
    assert solve('10 10\ndegzktzylu\nfiaiqzzwye\ndvqmtbhfsm\nvkkphtolek\nkvotlpkdke\nojymadmacy\nvdhbfmqtms\nehztyzgkul\nifzzwiaqey\njomdamyayc\n') == 'NO\n'
    assert solve('11 12\nmrayamlnnrly\ndnmehlkavble\nobhcgdqrmsoc\nqgrhujclnbgp\ndsgchoomrbqc\njbuprqgnlgch\nhpxsdviqsghc\nedfzogzyncro\nvgdcxhhsqpis\ngcoofernydzz\nlbhemdlvanke\n') == 'YES\n'
    assert solve('12 11\nxzzklcrswtt\netilqctsxcn\nztsmytirrzh\nztxktswcrlz\nluqptddndxp\nieevrjjsbbj\nemgfsdzffel\nshzmzrrtiyt\nejivbsbjjre\ninelcsxctqt\nqplpxndddtu\nglefeffdzsm\n') == 'YES\n'
    assert solve('11 11\njuiftzrfimy\ndbsdamgumql\nsmdqabugldm\nficlgivwuaj\ncksptabcerv\nidpqkwsvqkk\ncifagiwvjlu\nsacrtkcbvpe\nrjrpjjnnvpv\npwikkdvskqq\nizjmtufryfi\n') == 'YES\n'
    assert solve('12 12\npieutghhfuzd\nfjatrafqqota\nzzvzpsokqlks\nthhfpdeiuzug\nzpfcszvruspu\nrqfqfaajttoa\nybsvgtnsctol\nsrvuzufprpsz\ngsnrylsbvott\ntgvurktgddza\npkoqzsvzzkls\nrgtdtavguzdk\n') == 'NO\n'
    assert solve('11 12\naejnybfwyucf\nfldyxbizluvu\nwvvnalhgyxvk\nejorbejoorbo\ndfetabsxrutv\nbsrutdfvetax\nbiluvfluayxz\nbfyucdefjnyw\nlhyxvwvkvnag\nndmpzpjxuiab\npjuiandbmpzx\n') == 'NO\n'
    assert solve('12 11\nignriturmqu\nrgdlmlxtzum\noesojunquoy\nirnuiqrgutm\nvjabzimfyaf\ntcfacmhzbmo\nmtdxrulgmlz\nzfamvabjfiy\nczfhtmacomb\njqsnoooeyuu\namwycotenas\ncewtaaymson\n') == 'YES\n'
    assert solve('11 11\ndtunlxaqwhy\nqutalhndyxw\nifxboiejjiv\nyrdquybsaxd\nzpsckahbfbe\nooosvrsocrc\njxfeoibivij\njjylwwjtjgz\nsdrbuxqydya\nbsphkbczeaf\ntyejwgljzwe\n') == 'NO\n'
    assert solve('4 4\ndqsh\niefi\nqdhs\neiif\n') == 'YES\n'
    assert solve('12 12\ntcjbfnoikqgi\nqnnpryzflcef\nagdzieukjutu\nffzyepnqclrn\nkuuetzdaujig\noywsialqlusj\nkqjvjhycxqox\nqjlasswouliy\niiongbjtqkfc\ncxyhovjkqxjq\npvpkgiaseuhr\nsraihkppuegv\n') == 'YES\n'
    assert solve('11 12\nukwvqkcpyrkn\nkukkcvqypnwg\nwtvpxumtxlfp\ntwfumpxxtpvl\nmhvkrtgsrkyu\nhipuptngdkxq\nhmytgkgrsuvk\nvahvsdljsphx\navhdlvssjxhp\nihxtnupdgqpk\nssuwuwuootut\n') == 'NO\n'
    assert solve('12 11\neuxovksficw\nstcvfitjqvi\nqctvtvfisij\nybnnbilsucm\ndqenisymtdw\ndnrdrvlmwrr\nteqnydixdsm\nixuoscvxekf\nnsfrpulgazu\nwrndlrrrdvm\nafsrlzpunug\nunbnlcbmyis\n') == 'NO\n'
    assert solve('11 11\nqdrdqqooddd\noldloohstlm\nqdddqqooddr\nvmemvvvdamp\nyxmxyyrpsxx\nggqggguuvgq\nolmlooshtld\nvmpmvvdvame\ndjcjddxzhjv\nyxxxyyprsxm\ndjvjddzxhjc\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
