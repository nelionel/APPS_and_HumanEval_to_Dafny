import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n4\nLRUD\n4\nLURD\n5\nRRUDU\n5\nLLDDR\n') == '1 2\n1 4\n3 4\n-1\n'
    assert solve('1\n10\nRULLDRRULD\n') == '7 10\n'
    assert solve('1\n23\nRUURRDDLLUUURRRDDDLLLUD\n') == '22 23\n'
    print('OK')

if __name__ == '__main__':
    main()
