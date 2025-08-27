import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\nRURD\n') == '2\n'
    assert solve('6\nRRULDD\n') == '2\n'
    assert solve('26\nRRRULURURUULULLLDLDDRDRDLD\n') == '7\n'
    assert solve('3\nRLL\n') == '2\n'
    assert solve('4\nLRLR\n') == '4\n'
    assert solve('5\nLRDLR\n') == '4\n'
    assert solve('10\nDDRDUULUDD\n') == '3\n'
    assert solve('1\nD\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
