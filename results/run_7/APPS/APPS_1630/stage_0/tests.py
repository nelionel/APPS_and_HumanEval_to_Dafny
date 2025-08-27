import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\nDINAMO BYTECITY\nFOOTBALL MOSCOW\n') == 'YES\nDIN\nFOO\n'
    assert solve('2\nDINAMO BYTECITY\nDINAMO BITECITY\n') == 'NO\n'
    assert solve('3\nPLAYFOOTBALL MOSCOW\nPLAYVOLLEYBALL SPB\nGOGO TECHNOCUP\n') == 'YES\nPLM\nPLS\nGOG\n'
    assert solve('3\nABC DEF\nABC EFG\nABD OOO\n') == 'YES\nABD\nABE\nABO\n'
    assert solve('3\nABC DEF\nABC EFG\nABC EEEEE\n') == 'NO\n'
    assert solve('3\nABC DEF\nABC EFG\nABD CABA\n') == 'YES\nABD\nABE\nABC\n'
    assert solve('3\nABC DEF\nABC EFG\nABD EABA\n') == 'NO\n'
    assert solve('1\nAAA AAA\n') == 'YES\nAAA\n'
    assert solve('1\nAAAAAAAAAAAAAAAAAAAA ZZZZZZZZZZZZZZZZZZZZ\n') == 'YES\nAAA\n'
    assert solve('5\nADAC BABC\nABB DCB\nABB BCDC\nDBAC BAC\nDBBC DBC\n') == 'YES\nADA\nABD\nABB\nDBA\nDBB\n'
    assert solve('5\nIAH HJIE\nIAH FJK\nIAH BIAA\nIAH AFG\nIAH DEFF\n') == 'YES\nIAH\nIAF\nIAB\nIAA\nIAD\n'
    assert solve('10\nIJGDI KHB\nHBI CKKCG\nFHE GCAA\nEDCGH HHICE\nGFH AIHD\nHED KIK\nDCK BCFIJ\nFFIHE FDB\nJGB AKKI\nIJD CAG\n') == 'YES\nIJG\nHBI\nFHE\nEDC\nGFH\nHED\nDCK\nFFI\nJGB\nIJD\n'
    assert solve('10\nEDBG IGGAC\nEDBG GIKAG\nEDBG IKGEI\nEDBG AJEG\nEDBG HAD\nEDBG ACKK\nEDBG FEDE\nEDBG DAB\nEDBG CCJBD\nEDBG KKGFB\n') == 'NO\n'
    assert solve('10\nADE GBH\nJJDGJ AAF\nJJDGJ BBKG\nADE FKH\nADE CIA\nAIE JCBJ\nAIE BBJB\nEBAK JDB\nJJDGJ IDBG\nCEJE FIG\n') == 'YES\nADG\nJJA\nJJB\nADF\nADC\nAIJ\nAIB\nEBA\nJJI\nCEJ\n'
    print('OK')

if __name__ == '__main__':
    main()
