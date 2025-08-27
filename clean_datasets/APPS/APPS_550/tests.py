import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1_wat\n2\n2_wat\nwat_1\n') == 'Yes\n'
    assert solve('000\n3\n00\nooA\noOo\n') == 'No\n'
    assert solve('_i_\n3\n__i_\n_1_\nI\n') == 'No\n'
    assert solve('La0\n3\n2a0\nLa1\n1a0\n') == 'No\n'
    assert solve('abc\n1\naBc\n') == 'No\n'
    assert solve('0Lil\n2\nLIL0\n0Ril\n') == 'Yes\n'
    assert solve('iloO\n3\niIl0\noIl0\nIooO\n') == 'Yes\n'
    assert solve('L1il0o1L1\n5\niLLoLL\noOI1Io10il\nIoLLoO\nO01ilOoI\nI10l0o\n') == 'Yes\n'
    assert solve('ELioO1lOoOIOiLoooi1iolul1O\n7\nOoEIuOIl1ui1010uiooOoi0Oio001L0EoEolO0\nOLIoOEuoE11u1u1iLOI0oO\nuEOuO0uIOOlO01OlEI0E1Oo0IO1LI0uE0LILO0\nEOo0Il11iIOOOIiuOiIiiLOLEOOII001EE\niOoO0LOulioE0OLIIIulli01OoiuOOOoOlEiI0EiiElIIu0\nlE1LOE1Oil\n1u0EOliIiIOl1u110il0l1O0u\n') == 'Yes\n'
    assert solve('0blo7X\n20\n1oobb6\nXIXIO2X\n2iYI2\n607XXol\n2I6io22\nOl10I\nbXX0Lo\nolOOb7X\n07LlXL\nlXY17\n12iIX2\n7lL70\nbOo11\n17Y6b62\n0O6L7\n1lX2L\n2iYl6lI\n7bXIi1o\niLIY2\n0OIo1X\n') == 'Yes\n'
    assert solve('lkUL\n25\nIIfL\nokl\nfoo\ni0U\noko\niIoU\nUUv\nvli\nv0Uk\n0Of\niill\n1vkl\nUIf\nUfOO\nlvLO\nUUo0\nIOf1\nlovL\nIkk\noIv\nLvfU\n0UI\nkol\n1OO0\n1OOi\n') == 'Yes\n'
    assert solve('L1lo\n3\nOOo1\nL1lo\n0lOl\n') == 'No\n'
    assert solve('LIoooiLO\n5\nLIoooiLO\nl0o01I00\n0OOl0lLO01\nil10i0\noiloi\n') == 'No\n'
    assert solve('1i1lQI\n7\nuLg1uLLigIiOLoggu\nLLLgIuQIQIIloiQuIIoIO0l0o000\n0u1LQu11oIuooIl0OooLg0i0IQu1O1lloI1\nQuQgIQi0LOIliLOuuuioLQou1l\nlLIO00QLi01LogOliOIggII1\no0Ll1uIOQl10IL0IILQ\n1i1lQI\n') == 'No\n'
    assert solve('oIzz1\n20\n1TTl0O\nloF0LT\n1lLzo\noi0Ov\nFlIF1zT\nzoITzx\n0TIFlT\nl1vllil\nOviix1F\nLFvI1lL\nLIl0loz\nixz1v\n1i1vFi\nTIFTol\noIzz1\nIvTl0o\nxv1U0O\niiiioF\n1oiLUlO\nxToxv1\n') == 'No\n'
    assert solve('00L0\n25\n0il\nIlkZ\nL0I\n00L0\nBd0\nZLd\n0d1k\nddk\nIdl\nkBd\nkBOL\nZ1lI\nkBL\nLOko\noZ0i\nZ1lO\nLiOk\niBld\nLO0d\ndIo\nZ10\n1k1i\n0o0L\nIoBd\ni0B0\n') == 'No\n'
    assert solve('Z\n1\nz\n') == 'No\n'
    assert solve('0\n1\no\n') == 'No\n'
    assert solve('0\n1\nO\n') == 'No\n'
    assert solve('o\n1\n0\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
