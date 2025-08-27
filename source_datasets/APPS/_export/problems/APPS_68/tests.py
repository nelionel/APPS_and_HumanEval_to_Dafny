import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\nRURUU\n-2 3\n') == '3\n'
    assert solve('4\nRULR\n1 1\n') == '0\n'
    assert solve('3\nUUU\n100 100\n') == '-1\n'
    assert solve('6\nUDUDUD\n0 1\n') == '-1\n'
    assert solve('100\nURDLDDLLDDLDDDRRLLRRRLULLRRLUDUUDUULURRRDRRLLDRLLUUDLDRDLDDLDLLLULRURRUUDDLDRULRDRUDDDDDDULRDDRLRDDL\n-59 -1\n') == '58\n'
    assert solve('8\nUUULLLUU\n-3 0\n') == '-1\n'
    assert solve('9\nUULUURRUU\n6379095 -4\n') == '-1\n'
    assert solve('5\nDUUUD\n2 3\n') == '5\n'
    assert solve('2\nUD\n2 0\n') == '2\n'
    assert solve('5\nLRLRL\n-3 2\n') == '3\n'
    assert solve('4\nRRRR\n-6 0\n') == '-1\n'
    assert solve('1\nR\n0 0\n') == '-1\n'
    assert solve('1\nU\n0 1\n') == '0\n'
    assert solve('14\nRULDRULDRULDRR\n2 6\n') == '5\n'
    assert solve('2\nUU\n-4 4\n') == '-1\n'
    assert solve('3\nLRU\n0 -1\n') == '1\n'
    assert solve('4\nDRRD\n1 3\n') == '4\n'
    assert solve('8\nUUUUDDDD\n5 -5\n') == '-1\n'
    assert solve('1\nR\n1 0\n') == '0\n'
    assert solve('3\nUUU\n-1 0\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
