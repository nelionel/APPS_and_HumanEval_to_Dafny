import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 2\nDI\n') == 'Poor Dima!\n'
    assert solve('2 2\nMA\nID\n') == 'Poor Inna!\n'
    assert solve('5 5\nDIMAD\nDIMAI\nDIMAM\nDDMAA\nAAMID\n') == '4\n'
    assert solve('1 1\nI\n') == 'Poor Dima!\n'
    assert solve('5 5\nDIMAD\nADDDI\nMDDDM\nIDDDA\nDAMID\n') == 'Poor Inna!\n'
    assert solve('5 5\nAAAAA\nAAAAA\nAAAAA\nAAAAA\nAAAAA\n') == 'Poor Dima!\n'
    assert solve('1 1\nD\n') == 'Poor Dima!\n'
    assert solve('1 4\nDIMA\n') == '1\n'
    assert solve('4 1\nD\nI\nM\nA\n') == '1\n'
    assert solve('2 2\nDI\nAM\n') == 'Poor Inna!\n'
    assert solve('2 2\nDI\nMA\n') == 'Poor Dima!\n'
    assert solve('5 5\nDIADD\nDMADD\nDDDID\nAMMMD\nMIDAD\n') == '3\n'
    assert solve('10 10\nDIDDIMDIDD\nDMDDAADIDD\nDADDDDDMDD\nDDDDDDDADD\nDIDDDDIDDD\nDMDDDDMDDD\nDADDDDADID\nDDIMDDDDMD\nDDAADDIAAD\nDDDDDDMADD\n') == '4\n'
    assert solve('14 34\nDDDDDDDDDDDDIMADDDDDDDDDDDDDDDIMAD\nDDDDDDIMADDDDDDDDDDDDDDDDDDDDDIMAD\nDDDDDDDDDDDDDIDDDDDDDDDDDIDIMIDIMA\nDDDDDDIMDDDDDDDDDDDDDIDDDDDDDDDDDD\nDDDDDDDDDDDDDDDDDMADDDDDDDDDDDDDMD\nDDDDDDIMIDDDDDDDDDDDDIMIDIMIDDDIDD\nDDDDDDDDDDDDDDDDDMIMDDDDIMDDIMADIM\nDDDDDDDDDDDADIMADIDDDDDDIDIMADADDD\nDDDDDDDDIDDDDDDDDDDDDDDDDMADIMDDAM\nDMDDDDDDDDDDDDIMADIMDDDDDMADDDMIDI\nDDDDDDDDIMDDDDDDDDDDIDIMADIDDDDMAD\nDDDIDDDDDDDDDDMIDIMADADADIMADIMAAD\nDDDADDDDDDDDDIMIMADIDDMDMAMIDMDDDM\nDIDIDDDDDDIIAAMMAIMIDADAAAMDIDDDID\n') == 'Poor Inna!\n'
    assert solve('9 6\nDIMADD\nIDDDDD\nMDDDDD\nADDDDD\nDIMADD\nIDDDDD\nMDDDDD\nADDDDD\nDDDDDD\n') == '2\n'
    assert solve('1 1\nM\n') == 'Poor Dima!\n'
    assert solve('1 1\nA\n') == 'Poor Dima!\n'
    assert solve('1 4\nIMAD\n') == 'Poor Dima!\n'
    print('OK')

if __name__ == '__main__':
    main()
