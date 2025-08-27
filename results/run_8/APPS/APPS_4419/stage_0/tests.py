import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n5 5\n13 42\n18 4\n1337 420\n123456789 1000000000\n100500 9000\n') == '0\n3\n2\n92\n87654322\n9150\n'
    assert solve('1\n5 5\n') == '0\n'
    assert solve('11\n5 5\n13 42\n18 4\n1337 420\n123456789 1000000000\n100500 9000\n5 5\n13 42\n18 4\n1337 420\n123456789 1000000000\n') == '0\n3\n2\n92\n87654322\n9150\n0\n3\n2\n92\n87654322\n'
    assert solve('2\n5 5\n5 5\n') == '0\n0\n'
    assert solve('4\n5 5\n5 5\n5 5\n5 5\n') == '0\n0\n0\n0\n'
    assert solve('7\n2 2\n2 2\n2 2\n2 2\n2 2\n2 2\n2 2\n') == '0\n0\n0\n0\n0\n0\n0\n'
    assert solve('3\n7 7\n2 2\n3 3\n') == '0\n0\n0\n'
    print('OK')

if __name__ == '__main__':
    main()
