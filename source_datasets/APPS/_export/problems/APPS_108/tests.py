import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('aacceeggiikkmmooqqssuuwwyy\n') == 'abcdefghijklmnopqrstuvwxyz\n'
    assert solve('thereisnoanswer\n') == '-1\n'
    assert solve('jqcfvsaveaixhioaaeephbmsmfcgdyawscpyioybkgxlcrhaxs\n') == '-1\n'
    assert solve('rtdacjpsjjmjdhcoprjhaenlwuvpfqzurnrswngmpnkdnunaendlpbfuylqgxtndhmhqgbsknsy\n') == '-1\n'
    assert solve('aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n') == 'abcdefghijklmnopqrstuvwxyzaaaaaaaaaaaaaaaaaa\n'
    assert solve('abcdefghijklmnopqrstuvwxxx\n') == 'abcdefghijklmnopqrstuvwxyz\n'
    assert solve('abcdefghijklmnopqrstuvwxya\n') == 'abcdefghijklmnopqrstuvwxyz\n'
    assert solve('aaaaaaaaaaaaaaaaaaaaaaaaaa\n') == 'abcdefghijklmnopqrstuvwxyz\n'
    assert solve('cdaaaaaaaaabcdjklmnopqrstuvwxyzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz\n') == 'cdabcdefghijklmnopqrstuvwxyzxyzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz\n'
    assert solve('zazaaaaaaaaaaaaaaaaaaaaaaaaa\n') == 'zazbcdefghijklmnopqrstuvwxyz\n'
    assert solve('abcdefghijklmnopqrstuvwxyz\n') == 'abcdefghijklmnopqrstuvwxyz\n'
    assert solve('abbbefghijklmnopqrstuvwxyz\n') == 'abcdefghijklmnopqrstuvwxyz\n'
    assert solve('aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n') == 'abcdefghijklmnopqrstuvwxyzaaaaaaaaaaaaaaaaaaaa\n'
    assert solve('aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n') == 'abcdefghijklmnopqrstuvwxyzaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n'
    assert solve('aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n') == 'abcdefghijklmnopqrstuvwxyzaaaaaaaaaaaaa\n'
    assert solve('abcdefghijklmaopqrstuvwxyz\n') == 'abcdefghijklmnopqrstuvwxyz\n'
    assert solve('abcdefghijklmnopqrstuvwxyx\n') == 'abcdefghijklmnopqrstuvwxyz\n'
    assert solve('aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n') == 'abcdefghijklmnopqrstuvwxyzaaaaaaaaaaaaaaaaa\n'
    assert solve('aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n') == 'abcdefghijklmnopqrstuvwxyzaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n'
    assert solve('aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n') == 'abcdefghijklmnopqrstuvwxyzaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n'
    print('OK')

if __name__ == '__main__':
    main()
