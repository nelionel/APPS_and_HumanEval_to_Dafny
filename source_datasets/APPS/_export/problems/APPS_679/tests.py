import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('.BAC.\n') == 'Yes\n'
    assert solve('AA..CB\n') == 'No\n'
    assert solve('.\n') == 'No\n'
    assert solve('ACB.AAAAAA\n') == 'Yes\n'
    assert solve('B.BC.BBBCA\n') == 'Yes\n'
    assert solve('BA..CAB..B\n') == 'Yes\n'
    assert solve('CACCBAA.BC\n') == 'Yes\n'
    assert solve('.CAACCBBA.CBB.AC..BABCCBCCB..B.BC..CBC.CA.CC.C.CC.B.A.CC.BBCCBB..ACAACAC.CBCCB.AABAAC.CBCC.BA..CCBC.\n') == 'Yes\n'
    assert solve('A\n') == 'No\n'
    assert solve('..\n') == 'No\n'
    assert solve('BC\n') == 'No\n'
    assert solve('CAB\n') == 'Yes\n'
    assert solve('A.CB\n') == 'No\n'
    assert solve('B.ACAA.CA..CBCBBAA.B.CCBCB.CAC.ABC...BC.BCCC.BC.CB\n') == 'Yes\n'
    assert solve('B.B...CC.B..CCCB.CB..CBCB..CBCC.CCBC.B.CB..CA.C.C.\n') == 'No\n'
    assert solve('AA.CBAABABCCC..B..B.ABBABAB.B.B.CCA..CB.B...A..CBC\n') == 'Yes\n'
    assert solve('CA.ABB.CC.B.C.BBBABAAB.BBBAACACAAA.C.AACA.AAC.C.BCCB.CCBC.C..CCACA.CBCCB.CCAABAAB.AACAA..A.AAA.\n') == 'No\n'
    assert solve('.CBBBB.ACC.C..ABBAAB.ACAACCCAABAAAB.AACAAA.B.BAAA.CCAC.B.ACACCCCAAAACCBC.ABBAB.BCBCB.CAAACCCC.A.....\n') == 'No\n'
    assert solve('CBC...AC.BBBB.BBABABA.CAAACC.AAABB..A.BA..BC.CBBBC.BBBBCCCAA.ACCBB.AB.C.BA..CC..AAAC...AB.A.AAABBA.A\n') == 'No\n'
    assert solve('CC.AAAC.BA.BBB.AABABBCCAA.A.CBCCB.B.BC.ABCBCBBAA.CACA.CCCA.CB.CCB.A.BCCCB...C.A.BCCBC..B.ABABB.C.BCB\n') == 'Yes\n'
    print('OK')

if __name__ == '__main__':
    main()
