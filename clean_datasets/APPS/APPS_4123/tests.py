import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\nABACABA\n') == 'AB\n'
    assert solve('5\nZZZAA\n') == 'ZZ\n'
    assert solve('26\nQWERTYUIOPASDFGHJKLZXCVBNM\n') == 'AS\n'
    assert solve('2\nQA\n') == 'QA\n'
    assert solve('2\nWW\n') == 'WW\n'
    assert solve('11\nGGRRAATTZZZ\n') == 'ZZ\n'
    assert solve('50\nNYQAHBYYOXLTRYQDMVENEMAQNBAKGLGQOLXNAIFNQTOCLNNQIA\n') == 'NQ\n'
    assert solve('100\nURXCAIZFIBNJTPCZHBQIBCILLPXZCFGMKKZMNPLCYGAVJVIBMCZEBSJWPSCPQDYCTTKPOKIJRSKIZPDGCHVOUTMPNECYORSFZFNC\n') == 'IB\n'
    assert solve('100\nAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA\n') == 'AA\n'
    assert solve('10\nSQSQSQSQTG\n') == 'SQ\n'
    assert solve('5\nAZAZA\n') == 'AZ\n'
    assert solve('15\nMIRZOYANOVECLOX\n') == 'AN\n'
    assert solve('9\nEGORLETOV\n') == 'EG\n'
    assert solve('8\nPUTINVOR\n') == 'IN\n'
    assert solve('7\nKADUROV\n') == 'AD\n'
    assert solve('6\nAZAZAZ\n') == 'AZ\n'
    assert solve('3\nLOL\n') == 'LO\n'
    assert solve('3\nKEK\n') == 'EK\n'
    assert solve('5\nFUFEL\n') == 'EL\n'
    assert solve('9\nMIKEPIDOR\n') == 'DO\n'
    print('OK')

if __name__ == '__main__':
    main()
