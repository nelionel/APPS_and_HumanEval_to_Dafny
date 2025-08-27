import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1\n0 0\n2 3\n') == '3\n'
    assert solve('2 3\n1 6\n6 1\n10 1\n1 10\n7 7\n') == '4\n'
    assert solve('1 2\n0 0\n0 0\n0 0\n') == '1\n'
    assert solve('7 3\n0 8\n3 8\n2 7\n0 10\n5 5\n7 0\n3 5\n6 6\n3 11\n11 5\n') == '6\n'
    assert solve('1 1\n0 0\n0 0\n') == '1\n'
    assert solve('2 1\n0 0\n0 0\n0 0\n') == '1\n'
    assert solve('1 1\n279 365\n566 88\n') == '0\n'
    assert solve('1 2\n244 520\n590 781\n867 704\n') == '262\n'
    assert solve('2 1\n469 963\n697 509\n456 80\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
