import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('CSS\nCSR\n') == '2\n'
    assert solve('SSR\nSSR\n') == '3\n'
    assert solve('RRR\nSSS\n') == '0\n'
    assert solve('SSS\nSSS\n') == '3\n'
    assert solve('CCC\nSSS\n') == '0\n'
    assert solve('RSC\nRCS\n') == '1\n'
    assert solve('CCC\nSCS\n') == '1\n'
    assert solve('RRC\nCRS\n') == '1\n'
    assert solve('CSS\nSSC\n') == '1\n'
    assert solve('RCR\nCRC\n') == '0\n'
    assert solve('SRC\nRSC\n') == '1\n'
    assert solve('CRS\nCRS\n') == '3\n'
    assert solve('SRR\nCRR\n') == '2\n'
    assert solve('RSC\nRCC\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
