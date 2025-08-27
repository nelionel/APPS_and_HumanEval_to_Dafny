import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('13\npobeeeedaaaaa\n') == 'pobeda\n'
    assert solve('22\niiiimpleeemeentatiioon\n') == 'implemeentatioon\n'
    assert solve('18\naeiouyaaeeiioouuyy\n') == 'aeiouyaeeioouy\n'
    assert solve('24\naaaoooiiiuuuyyyeeeggghhh\n') == 'aoiuyeggghhh\n'
    assert solve('36\naeiouyaaeeiioouuyyaaaeeeiiiooouuuyyy\n') == 'aeiouyaeeioouyaeiouy\n'
    assert solve('100\noiyufyyyioueoudosizoryuoedatenougiuaeuouuyoiimaeigeeycewuooyovacoiyuaygfuuaiaeuahuieeafxsciylaebeufi\n') == 'oiyufyioueoudosizoryuoedatenougiuaeuouyoimaeigeeycewuooyovacoiyuaygfuaiaeuahuieeafxsciylaebeufi\n'
    assert solve('200\nmmffggzvuuzzlkafduueqocuybiiaaeeoiioouaaurccuqoouuooooooyjjtyyxxiipneeueyuuoyxxhhkaaooooyaaauuoppzabuuoiiuuggcciissuugejjiirruummsiifaauyypauwoofiemzaeeeeeeiioozzttyyidaaaiggizzerkooooeeepueeauuppthhb\n') == 'mmffggzvuzzlkafdueqocuybiaeeoioouaurccuqoouoyjjtyxxipneeueyuoyxxhhkaoyauoppzabuoiuggccissugejjirrummsifauypauwoofiemzaeioozzttyidaiggizzerkoepueeauppthhb\n'
    assert solve('1\no\n') == 'o\n'
    assert solve('1\ne\n') == 'e\n'
    assert solve('1\nf\n') == 'f\n'
    assert solve('1\na\n') == 'a\n'
    assert solve('2\nee\n') == 'ee\n'
    assert solve('2\noo\n') == 'oo\n'
    assert solve('4\neeoo\n') == 'eeoo\n'
    assert solve('7\nooeeeee\n') == 'ooe\n'
    assert solve('75\noiaaaiiioyoeuauieeeeyauioyaiuyueeoaiiyeauyuauuyueoioueieeaaeyiyeyyaiooouyoo\n') == 'oiaioyoeuauieyauioyaiuyueeoaiyeauyuauyueoioueieeaeyiyeyaiouyoo\n'
    assert solve('5\noooee\n') == 'oee\n'
    assert solve('8\neeeaaeee\n') == 'eae\n'
    assert solve('10\noaaoooaaoo\n') == 'oaoaoo\n'
    assert solve('5\nooeoo\n') == 'ooeoo\n'
    print('OK')

if __name__ == '__main__':
    main()
