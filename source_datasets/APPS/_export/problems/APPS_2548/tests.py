import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n3\n120\n5\n11011\n6\n600005\n') == '3\n6\n1\n'
    assert solve('11\n1\n0\n1\n1\n1\n2\n1\n3\n1\n4\n1\n5\n1\n6\n1\n7\n1\n8\n1\n9\n26\n11140000000090000000002111\n') == '0\n1\n0\n0\n0\n0\n0\n0\n0\n0\n37\n'
    print('OK')

if __name__ == '__main__':
    main()
