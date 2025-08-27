import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('AC|T\nL\n') == 'AC|TL\n'
    assert solve('|ABC\nXYZ\n') == 'XYZ|ABC\n'
    assert solve('W|T\nF\n') == 'Impossible\n'
    assert solve('ABC|\nD\n') == 'Impossible\n'
    assert solve('A|BC\nDEF\n') == 'ADF|BCE\n'
    assert solve('|\nABC\n') == 'Impossible\n'
    assert solve('|\nZXCVBANMIO\n') == 'XVAMO|ZCBNI\n'
    assert solve('|C\nA\n') == 'A|C\n'
    assert solve('|\nAB\n') == 'B|A\n'
    assert solve('A|XYZ\nUIOPL\n') == 'Impossible\n'
    assert solve('K|B\nY\n') == 'Impossible\n'
    assert solve('EQJWDOHKZRBISPLXUYVCMNFGT|\nA\n') == 'Impossible\n'
    assert solve('|MACKERIGZPVHNDYXJBUFLWSO\nQT\n') == 'Impossible\n'
    assert solve('ERACGIZOVPT|WXUYMDLJNQS\nKB\n') == 'ERACGIZOVPTB|WXUYMDLJNQSK\n'
    assert solve('CKQHRUZMISGE|FBVWPXDLTJYN\nOA\n') == 'CKQHRUZMISGEA|FBVWPXDLTJYNO\n'
    assert solve('V|CMOEUTAXBFWSK\nDLRZJGIYNQHP\n') == 'VDLRZJGIYNQHP|CMOEUTAXBFWSK\n'
    assert solve('QWHNMALDGKTJ|\nPBRYVXZUESCOIF\n') == 'QWHNMALDGKTJF|PBRYVXZUESCOI\n'
    assert solve('|\nFXCVMUEWZAHNDOSITPRLKQJYBG\n') == 'XVUWANOIPLQYG|FCMEZHDSTRKJB\n'
    assert solve('IB|PCGHZ\nFXWTJQNEKAUM\n') == 'Impossible\n'
    assert solve('EC|IWAXQ\nJUHSRKGZTOMYN\n') == 'ECJUHRGTMN|IWAXQSKZOY\n'
    print('OK')

if __name__ == '__main__':
    main()
