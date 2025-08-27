import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('MFM\n') == '1\n'
    assert solve('MMFF\n') == '3\n'
    assert solve('FFMMM\n') == '0\n'
    assert solve('MMFMMFFFFM\n') == '7\n'
    assert solve('MFFFMMFMFMFMFFFMMMFFMMMMMMFMMFFMMMFMMFMFFFMMFMMMFFMMFFFFFMFMFFFMMMFFFMFMFMFMFFFMMMMFMMFMMFFMMMMMMFFM\n') == '54\n'
    assert solve('MFFMFMFFMM\n') == '5\n'
    assert solve('MFFFFFMFFM\n') == '7\n'
    assert solve('MMMFMFFFFF\n') == '8\n'
    assert solve('MMMMMFFMFMFMFMMFMMFFMMFMFFFFFFFMFFFMMMMMMFFMMMFMFMMFMFFMMFMMMFFFFFMMMMMFMMMMFMMMFFMFFMFFFMFFMFFMMFFM\n') == '58\n'
    assert solve('MMMMFMMMMMFFMMFMFMMMFMMFMFMMFFFMMFMMMFFFMMMFMFFMFMMFFMFMFMFFMMMFMMFMFMFFFMFMFFFMFFMMMMFFFFFFFMMMFMFM\n') == '59\n'
    assert solve('MMMMFFFMMFMFMFMFFMMFFMFMFFFFFFFFFFFMMFFFFMFFFFFMFFMFFMMMFFMFFFFFFMFMMMMFMFFMFMFMMFFMFMFMFFFMMFMFFFFF\n') == '65\n'
    assert solve('MFMMFMF\n') == '4\n'
    assert solve('MFMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMFMMMMMMMMMMMMFMMMMMMMMMMMMMMMMMMMMMMMM\n') == '50\n'
    assert solve('FFFMFMMMMMMFMMMMMFFMFMMFMMFMMFFMMMMMMFFMFMMFFFFMFMMFFFMMFFMFMFMFFMMFMMMFMMFFM\n') == '45\n'
    assert solve('F\n') == '0\n'
    assert solve('M\n') == '0\n'
    assert solve('FF\n') == '0\n'
    assert solve('FM\n') == '0\n'
    assert solve('MF\n') == '1\n'
    assert solve('MM\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
