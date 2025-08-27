import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10 10\n1 2 3 4 1 2 3 4 100000 99999\n1\n2\n3\n4\n5\n6\n7\n8\n9\n10\n') == '6\n6\n6\n6\n6\n5\n4\n3\n2\n1\n'
    assert solve('8 3\n8 6 4 3 4 2 4 8\n6\n4\n2\n') == '3\n4\n5\n'
    assert solve('7 10\n1 3 8 6 2 2 7\n4\n2\n6\n3\n4\n4\n6\n2\n7\n4\n') == '3\n5\n2\n4\n3\n3\n2\n5\n1\n3\n'
    assert solve('10 2\n2 6 5 7 2 2 3 2 4 8\n1\n2\n') == '7\n7\n'
    assert solve('7 1\n68346 10956 76708 23018 84063 34833 80407\n1\n') == '7\n'
    assert solve('2 2\n8 4\n1\n1\n') == '2\n2\n'
    assert solve('1 5\n5\n1\n1\n1\n1\n1\n') == '1\n1\n1\n1\n1\n'
    assert solve('4 7\n3 1 4 2\n4\n1\n2\n3\n2\n4\n4\n') == '1\n4\n3\n2\n3\n1\n1\n'
    assert solve('4 3\n9 1 7 1\n1\n4\n2\n') == '3\n1\n2\n'
    assert solve('8 3\n9280 6676 2720 6172 8329 10413 3975 1394\n5\n6\n7\n') == '4\n3\n2\n'
    assert solve('1 1\n1\n1\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
