import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 1\n1\n2\n3\n4\n5\n') == '1 3 6 10 15 '
    assert solve('4 2\n2 5\n3 1\n5 3\n10 1\n') == '7 8 13 21 '
    assert solve('1 1\n66\n') == '66 '
    assert solve('2 2\n1 1\n1 1\n') == '2 3 '
    assert solve('2 2\n10 1\n10 1\n') == '11 21 '
    assert solve('1 5\n1 95 44 14 35\n') == '189 '
    assert solve('7 1\n80\n92\n24\n88\n40\n45\n7\n') == '80 172 196 284 324 369 376 '
    assert solve('1 2\n51 44\n') == '95 '
    assert solve('2 1\n19\n4\n') == '19 23 '
    assert solve('2 2\n1 10\n1 1\n') == '11 12 '
    assert solve('3 3\n3 9 4\n5 10 8\n4 4 7\n') == '16 30 37 '
    assert solve('10 3\n6 10 3\n2 7 9\n10 4 7\n6 3 4\n6 2 6\n8 4 4\n5 9 8\n6 9 7\n2 7 10\n2 6 2\n') == '19 32 39 43 49 53 61 68 78 80 '
    print('OK')

if __name__ == '__main__':
    main()
