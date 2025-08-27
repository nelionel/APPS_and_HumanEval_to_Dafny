import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 4 2 2\nUURDRDRL\n') == '1 1 0 1 1 1 1 0 6\n'
    assert solve('2 2 2 2\nULD\n') == '1 1 1 1\n'
    assert solve('1 1 1 1\nURDLUURRDDLLURDL\n') == '1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n'
    assert solve('15 17 8 9\nURRDLUULLDD\n') == '1 1 1 1 1 1 0 1 1 1 1 245\n'
    assert solve('15 17 8 9\nURRDLUULLDDDRRUR\n') == '1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 0 241\n'
    assert solve('15 17 8 9\nURRDLUULLDDDRRURR\n') == '1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 0 0 241\n'
    assert solve('1 2 1 1\nR\n') == '1 1\n'
    assert solve('2 1 1 1\nD\n') == '1 1\n'
    assert solve('1 2 1 2\nLR\n') == '1 1 0\n'
    assert solve('2 1 2 1\nUD\n') == '1 1 0\n'
    assert solve('4 4 2 2\nDRUL\n') == '1 1 1 1 12\n'
    assert solve('4 4 3 3\nLUDRUL\n') == '1 1 1 0 0 1 12\n'
    assert solve('15 17 8 9\nURRDLU\n') == '1 1 1 1 1 1 249\n'
    assert solve('15 17 8 9\nURRDLUULLDDR\n') == '1 1 1 1 1 1 0 1 1 1 1 1 244\n'
    assert solve('15 17 8 9\nURRDLUULLDDRR\n') == '1 1 1 1 1 1 0 1 1 1 1 1 0 244\n'
    assert solve('15 17 8 9\nURRDLUULLDDRRR\n') == '1 1 1 1 1 1 0 1 1 1 1 1 0 0 244\n'
    assert solve('15 17 8 9\nURRDLUULLDDRRRR\n') == '1 1 1 1 1 1 0 1 1 1 1 1 0 0 0 244\n'
    assert solve('15 17 8 9\nURRDLUULLDDRRRRU\n') == '1 1 1 1 1 1 0 1 1 1 1 1 0 0 0 1 243\n'
    print('OK')

if __name__ == '__main__':
    main()
