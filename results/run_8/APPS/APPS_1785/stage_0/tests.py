import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\nC\n') == '1\n'
    assert solve('2\nAG\n') == '4\n'
    assert solve('3\nTTT\n') == '1\n'
    assert solve('4\nGACT\n') == '256\n'
    assert solve('1\nT\n') == '1\n'
    assert solve('2\nAG\n') == '4\n'
    assert solve('3\nGCA\n') == '27\n'
    assert solve('5\nACGTC\n') == '1\n'
    assert solve('15\nAGCGAATCCCATTGT\n') == '14348907\n'
    assert solve('20\nTAAGCGACCAGGTGCTTTAC\n') == '511620083\n'
    assert solve('30\nCCTTTCGGGGCGCGTTGGCCTTTGTCCTGC\n') == '130653412\n'
    assert solve('318\nTATCAATCGGTACGTGCGCATCATTGTCAATCGGGCTTCATGGCTTGCGGGCGCTACCCGAGGGGAAGCTGCGGACAGGTAGGTAAGATACACACGAACCAAACGGAGTTATGTTGGATAAATTGGCTGGAAGGGCGTAGGTATATCGAGTCGCGGACCTGGCATAGACTATCAGGGGCAGCGGTACAAGGCAACCGTGAGCGGGGTCTGCCCACCATTAGACCGATGCGCCGGCTCGTATATGTGATTCTGGTGAAAAGTATCATGCCGGGACGCGTAATGACCCGGCTGGCTAATCCACCGTGGCAGCAAAATAAC\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
