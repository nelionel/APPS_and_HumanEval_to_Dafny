import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 4\nAAAA\nABCA\nAAAA\n') == 'Yes\n'
    assert solve('3 4\nAAAA\nABCA\nAADA\n') == 'No\n'
    assert solve('4 4\nYYYR\nBYBY\nBBBY\nBBBY\n') == 'Yes\n'
    assert solve('7 6\nAAAAAB\nABBBAB\nABAAAB\nABABBB\nABAAAB\nABBBAB\nAAAAAB\n') == 'Yes\n'
    assert solve('2 13\nABCDEFGHIJKLM\nNOPQRSTUVWXYZ\n') == 'No\n'
    assert solve('2 2\nAA\nAA\n') == 'Yes\n'
    assert solve('2 2\nAA\nAB\n') == 'No\n'
    assert solve('3 3\nAAA\nABA\nAAA\n') == 'Yes\n'
    assert solve('3 3\nAAA\nABA\nABA\n') == 'No\n'
    assert solve('10 10\nEGFJGJKGEI\nAKJHBGHIHF\nJBABBCFGEJ\nCJDJHJJKBD\nKHJIKKGGEK\nHHJHKHGEKF\nEKFCAJGGDK\nAFKBBFICAA\nFEDFAGHEKA\nCAAGIFHGGI\n') == 'No\n'
    assert solve('10 10\nHIICQRHPUJ\nBCDUKHMBFK\nPFTUIDOBOE\nQQPITLRKUP\nERMUJMOSMF\nMRSICEILQB\nODIGFNCHFR\nGHIOAFLHJH\nFBLAQNGEIF\nFDLEGDUTNG\n') == 'No\n'
    assert solve('2 50\nDADCDBCCDAACDBCAACADBCBDBACCCCDADCBACADBCCBDBCCBCC\nDADAADCABBBACCDDBABBBDCBACBCCCCDDADCDABADDDCABACDB\n') == 'Yes\n'
    assert solve('50 2\nAA\nCD\nEE\nFC\nED\nAF\nFC\nAD\nBA\nAF\nBF\nDA\nAC\nFC\nFA\nBF\nAD\nBB\nDC\nAF\nAA\nAD\nEE\nED\nCD\nFC\nFB\nBB\nDD\nEB\nBE\nCF\nDE\nAE\nFD\nAB\nFB\nAE\nBE\nFA\nCF\nFB\nDE\nED\nAD\nFA\nBB\nBF\nDA\nEE\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
