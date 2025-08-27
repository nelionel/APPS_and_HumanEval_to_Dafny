import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('bearbtear\n') == '6\n'
    assert solve('bearaabearc\n') == '20\n'
    assert solve('pbearbearhbearzqbearjkterasjhy\n') == '291\n'
    assert solve('pbearjbearbebearnbabcffbearbearwubearjezpiorrbearbearjbdlbearbearqbearjbearwipmsbearoaftrsebearzsnqb\n') == '4419\n'
    assert solve('bear\n') == '1\n'
    assert solve('a\n') == '0\n'
    assert solve('be\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
