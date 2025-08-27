import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('AbC\nDCbA\n') == '3 0\n'
    assert solve('ABC\nabc\n') == '0 3\n'
    assert solve('abacaba\nAbaCaBA\n') == '3 4\n'
    assert solve('zzzzz\nZZZZZ\n') == '0 5\n'
    assert solve('zzzZZZ\nZZZzzZ\n') == '5 1\n'
    assert solve('abcdefghijklmnopqrstuvwxyz\nABCDEFGHIJKLMNOPQRSTUVWXYZ\n') == '0 26\n'
    assert solve('abcdefghijklmnopqrstuvwxyz\nqrsimtabuvzhnwcdefgjklxyop\n') == '26 0\n'
    assert solve('l\nFPbAVjsMpPDTLkfwNYFmBDHPTDSWSOUlrBHYJHPM\n') == '1 0\n'
    assert solve('ncMeXssLHS\nuwyeMcaFatpInZVdEYpwJQSnVxLK\n') == '6 1\n'
    assert solve('DpiNBmCRFWxpdbfGOzvvOcemjructoAdEwegTvbVbfWWRPGyEAxGdDRWVlqNyGWMWHMrHAIZpyxvgaflrsVZhhZRouvpxrKXFZam\nwwPLFtNfPtJXvMLuHjKfYyaRhreNSWSzOvDpqHCGcqllACNPGHxReeFUCmAqIKXYytsSQwIxJzNiiUtgebVuwRmWpRALLyKAzyDPvgIGxALSaeeTIqm\n') == '66 12\n'
    assert solve('CCAE\ndcecc\n') == '0 3\n'
    assert solve('Dccb\nbeeeb\n') == '1 0\n'
    assert solve('Adc\neadeabcad\n') == '2 1\n'
    assert solve('DBAdeb\ndeeabcddadaa\n') == '3 2\n'
    assert solve('EDCED\neebeacdba\n') == '0 4\n'
    assert solve('CdAbD\ndecbde\n') == '2 2\n'
    assert solve('a\nB\n') == '0 0\n'
    assert solve('r\nqA\n') == '0 0\n'
    print('OK')

if __name__ == '__main__':
    main()
