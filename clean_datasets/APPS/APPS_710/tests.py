import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\nZCTH\n') == '2'
    assert solve('5\nZDATG\n') == '5'
    assert solve('6\nAFBAKC\n') == '16'
    assert solve('9\nAAABBBCCC\n') == '14'
    assert solve('8\nABCDABCD\n') == '13'
    assert solve('4\nNPGT\n') == '52'
    assert solve('10\nABABABABAB\n') == '13'
    assert solve('8\nBBAACCZZ\n') == '14'
    assert solve('50\nALWLSFLXYPQYMIWXMYMXFYMIVFYJDTJAIGVOAUDAIIAHKNNVTX\n') == '13'
    assert solve('30\nTHCVHIPLYOOFCNWQJMBMEDTXLTCKMF\n') == '10'
    assert solve('39\nIHESTJHHSZRSHNUSPGMHDTKOJFEFLAUDXUEQWLO\n') == '11'
    assert solve('33\nIQHJDOVAGCIAEBAIXQYQCDVZGVOYIIYPR\n') == '12'
    assert solve('32\nIWMQCTKRNXICANQUPLBOMDNRBOWWIXZB\n') == '14'
    assert solve('6\nNQNEVX\n') == '26'
    assert solve('17\nGNPBRASKVPECJKECD\n') == '16'
    assert solve('18\nKNGWZFHGQIADTBYWDC\n') == '6'
    assert solve('14\nZXPFXCBVESQGAE\n') == '7'
    assert solve('37\nINUZOUSGLBHKDEFTQANRPIYMIBFLRTYFNWIFQ\n') == '17'
    assert solve('50\nVKRGXLUWYURTRNGAODFLYCKAPHGPHGDLWIGXEYVOAVYYXVDRAB\n') == '12'
    assert solve('50\nGOHDHOWWPMZBSEKHDBDKLIYRFEPOUHIHOHPUMVDAQRZDJMUBWV\n') == '5'
    print('OK')

if __name__ == '__main__':
    main()
