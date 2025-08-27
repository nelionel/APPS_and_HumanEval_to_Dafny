import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('ouuokarinn\n') == '4\n'
    assert solve('banana\n') == '1\n'
    assert solve('nnn\n') == '3\n'
    assert solve('amanda\n') == '0\n'
    assert solve('a\n') == '1\n'
    assert solve('uuunnnuuunnn\n') == '81\n'
    assert solve('nunununu\n') == '1\n'
    assert solve('mandaluyong\n') == '0\n'
    assert solve('ivoulebsbi\n') == '1\n'
    assert solve('qmwknxcyrykskllhwnxlvlmckdhfpkuizzkeixxdvxlqyrspdtuccnbvpcvktzgmgvvebmdfdjsoyfhzigwvxrklbiunhzxjnayk\n') == '0\n'
    assert solve('rvqvupnfgn\n') == '1\n'
    assert solve('fjyakzltbxkzfnbpcofxoqelqfvzogkadeecvxiqextvhctrzzdrbjyyrfxfjarhyodqddpznxnvfrnoaavhldjvqvzhktzjyyvi\n') == '1\n'
    assert solve('uuuuuuunnn\n') == '63\n'
    assert solve('nnnnnnnnnnnnnnnnnnnnnuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuunnnnnnnnnnnnnnnnnnnnnuuuuuuuuuunnunnu\n') == '281595619\n'
    print('OK')

if __name__ == '__main__':
    main()
