import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2\nRU\n') == 'Yes\n'
    assert solve('1 2\nRU\n') == 'No\n'
    assert solve('-1 1000000000\nLRRLU\n') == 'Yes\n'
    assert solve('0 0\nD\n') == 'Yes\n'
    assert solve('0 0\nUURRDL\n') == 'Yes\n'
    assert solve('987654321 987654321\nUURRDL\n') == 'Yes\n'
    assert solve('4 2\nUURRDL\n') == 'No\n'
    assert solve('4 3\nUURRDL\n') == 'Yes\n'
    assert solve('4 4\nUURRDL\n') == 'Yes\n'
    assert solve('4 6\nUURRDL\n') == 'Yes\n'
    assert solve('4 7\nUURRDL\n') == 'No\n'
    assert solve('1000000000 1000000000\nUURRDL\n') == 'Yes\n'
    assert solve('-1 -1\nUR\n') == 'No\n'
    assert solve('1 1\nUURRDDLL\n') == 'No\n'
    assert solve('987654321 2\nUURDD\n') == 'Yes\n'
    assert solve('0 123456789\nRRULL\n') == 'Yes\n'
    assert solve('4 4\nUUUURRRRDDDDLLLL\n') == 'Yes\n'
    assert solve('-491226083 -49122610\nUDRLDURLDLLLDUDURLRDUUDDUUULUDRDRDUULURDRLLDDDLUDUURLUUDLLDULLLLDDLDDUU\n') == 'Yes\n'
    assert solve('-261597957 418556728\nLLLDLUDUULLRDDULLRRUDRDLULRLRLLRRUUDRRLRUDLRRLUDRDLLUUDUULRURLDLULUUULDDUURLRUDURRL\n') == 'Yes\n'
    assert solve('-771928144 -3\nRUDULULDRDLLLULDDUDDDDUDULRULRUULDDDURUDLUURULLLDLLDDRDDRLRURUULRUURRUDLDLDDRLLULRRDRRLLUULUDRUUDRRD\n') == 'Yes\n'
    print('OK')

if __name__ == '__main__':
    main()
