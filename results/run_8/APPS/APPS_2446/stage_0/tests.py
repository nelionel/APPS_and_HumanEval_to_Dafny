import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n2 6 3\n5\n1\n2\n3\n4\n6\n') == '1\n2\n2\n0\n1\n'
    assert solve('7\n10 20 3 15 1000 60 16\n10\n1\n2\n3\n4\n5\n6\n10\n20\n60\n1000\n') == '14\n0\n2\n2\n2\n0\n2\n2\n1\n1\n'
    assert solve('10\n2 2 4 3 2 4 4 2 4 2\n104\n3\n3\n1\n4\n1\n1\n4\n1\n1\n3\n1\n1\n4\n1\n1\n1\n4\n3\n1\n1\n4\n1\n1\n1\n1\n1\n4\n1\n1\n1\n4\n1\n1\n4\n1\n1\n1\n1\n1\n4\n4\n1\n3\n1\n4\n1\n1\n1\n4\n1\n2\n4\n1\n4\n1\n4\n1\n4\n3\n1\n2\n2\n4\n2\n1\n1\n2\n4\n4\n1\n2\n3\n1\n1\n4\n4\n4\n4\n4\n2\n2\n4\n1\n1\n1\n1\n4\n2\n1\n1\n4\n1\n4\n3\n4\n4\n1\n2\n3\n1\n2\n1\n3\n1\n') == '1\n1\n27\n5\n27\n27\n5\n27\n27\n1\n27\n27\n5\n27\n27\n27\n5\n1\n27\n27\n5\n27\n27\n27\n27\n27\n5\n27\n27\n27\n5\n27\n27\n5\n27\n27\n27\n27\n27\n5\n5\n27\n1\n27\n5\n27\n27\n27\n5\n27\n22\n5\n27\n5\n27\n5\n27\n5\n1\n27\n22\n22\n5\n22\n27\n27\n22\n5\n5\n27\n22\n1\n27\n27\n5\n5\n5\n5\n5\n22\n22\n5\n27\n27\n27\n27\n5\n22\n27\n27\n5\n27\n5\n1\n5\n5\n27\n22\n1\n27\n22\n27\n1\n27\n'
    print('OK')

if __name__ == '__main__':
    main()
