import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10\nZABCDBABCQ\n') == '2\n'
    assert solve('19\nTHREEONEFOURONEFIVE\n') == '0\n'
    assert solve('33\nABCCABCBABCCABACBCBBABCBCBCBCABCB\n') == '5\n'
    assert solve('50\nBMZBMWEYYDIADTLCOUEGMDBYFWURPWBPUVHIFNUAPWYNDMHTQV\n') == '0\n'
    assert solve('50\nKGKBHTYTSZOTWFLEGSJZZSZFWTZFPNSCGUEMWRCZQXYCIVDQNK\n') == '0\n'
    assert solve('50\nABBCACBCCACAAACAACACBCACABBAAABBBBCBAABCCCABBBABAA\n') == '1\n'
    assert solve('50\nBBBCCAABCBBBCAABBBBCBBCAACABACCBBACBACCACBBBABACCB\n') == '1\n'
    assert solve('50\nAABBBCCAACCBCBBAABBCCCCCAABABBACCACAAABABACACBACCA\n') == '0\n'
    assert solve('3\nABC\n') == '1\n'
    assert solve('3\nDEF\n') == '0\n'
    assert solve('41\nABCACBBACBABCCACABCBAABCAABBCCAACCBBAAABC\n') == '5\n'
    assert solve('50\nABCABCABCABCABCABCABCABCABCABCABCABCABCABCABCABCAB\n') == '16\n'
    assert solve('33\nABCDABCBABCCABACBCBBABCBCBCBCABCB\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
