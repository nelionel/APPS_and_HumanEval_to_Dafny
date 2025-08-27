import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 5 3 1 8\nBerBank University\nUniversity BerMall\nUniversity BerBank\n') == '11\n'
    assert solve('4 2 1 300 1000\na A\nA aa\naa AA\nAA a\n') == '5\n'
    assert solve('2 2 1 0 1\naca BCBA\nBCBA aca\n') == '3\n'
    assert solve('2 2 1 2 1\nBDDB C\nC BDDB\n') == '1\n'
    assert solve('2 3 1 1 9\nbacAB aAdb\nbacAB aAdb\n') == '6\n'
    assert solve('2 3 1 4 6\nAaCdC CdD\naBACc CdD\n') == '6\n'
    assert solve('1 2 1 2 1\nC BA\n') == '1\n'
    assert solve('1 3 1 1 4\nbCCCC BC\n') == '3\n'
    assert solve('1 4 3 1 1\nC bC\n') == '1\n'
    assert solve('1 3 2 1 1\nBBC B\n') == '1\n'
    assert solve('3 2 1 5 1\nBCA cBBBd\ncBBBd CdC\nCdC bbdAb\n') == '3\n'
    assert solve('5 3 2 1 1\nC CB\nCB C\nC d\nCB d\nCB C\n') == '6\n'
    assert solve('3 3 1 0 1\ncbcC A\nA aA\nA cbcC\n') == '7\n'
    assert solve('3 3 1 4 3\nc CADC\nCADC ABaD\nABaD c\n') == '5\n'
    assert solve('8 2 1 11 1\ndacdD cdDAA\ncdDAA dacdD\ndacdD bcCA\nbcCA B\nDDAA B\nDDAA daC\nAbCAc B\ndacdD daC\n') == '7\n'
    assert solve('12 4 1 2 8\nDA b\nDA dC\ndC b\nb DA\nb dC\nDA b\ndC b\nb dC\ndC DA\nDA dC\nDA b\nb dC\n') == '22\n'
    assert solve('27 8 1 0 1\nBcd A\nA b\nb BcDc\ndc dbaC\ndbaC dcCB\nB d\nd BbAc\nCBC b\nDBDca d\ncAbb AA\nAA Ba\ncAccb DBDca\ncb DdaB\nAAcBc Ba\nBa dc\ndc DDCd\nbcBDA da\nbDD ADD\nAA b\nb cb\ncb CCBbd\nCCBbd bcDdb\nbcDdb ddc\nddc C\nC Adc\nAdc BbAc\nBbAc DD\n') == '111\n'
    assert solve('22 85 1 36 1\ncdAd cBbCa\ncBbCa abBBc\nabBBc dddb\ndddb BBDA\nBBDA abBBc\nabBBc ADCad\naDaC cdAd\ncdAd D\nD acCbD\nAd DB\nDB C\nACb ca\nca ACb\nACb D\nD BBDA\nBBDA d\nd C\nC A\nA B\nB Ad\nAd cDD\ncDD ACb\n') == '21\n'
    assert solve('8 8 2 4 5\naBBba C\nCc CcBd\nd C\ndD dDba\ndDba c\nCc d\nd dD\ndD dDba\n') == '32\n'
    assert solve('4 10 6 2 7\nbbCc c\nd Bdccd\nBdccd c\nc Bdccd\n') == '24\n'
    print('OK')

if __name__ == '__main__':
    main()
