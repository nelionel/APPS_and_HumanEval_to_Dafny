import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2\n1 1\n6 1\n1 6\n1 1\n') == 'YES'
    assert solve('2 2\n4 4\n4 5\n5 4\n4 4\n') == 'NO'
    assert solve('3 3\n1 2 3\n4 5 6\n7 8 9\n1 4 7\n2 5 6\n3 8 9\n') == 'YES'
    assert solve('3 2\n5 3\n5 5\n2 3\n5 5\n3 5\n2 3\n') == 'YES'
    assert solve('3 4\n3 4 3 3\n3 7 5 5\n1 1 5 3\n3 3 7 3\n4 1 5 5\n3 1 5 3\n') == 'YES'
    assert solve('1 1\n321\n371\n') == 'NO'
    assert solve('1 1\n212055293\n212055293\n') == 'YES'
    assert solve('1 1\n603678362\n827177218\n') == 'NO'
    assert solve('3 3\n1 1 1\n1 2 1\n1 1 1\n1 1 2\n1 1 1\n2 1 1\n') == 'NO'
    assert solve('3 3\n1 1 1\n1 1 1\n2 1 1\n1 1 1\n1 2 1\n2 1 1\n') == 'NO'
    assert solve('3 3\n1 1 1\n1 2 1\n2 1 1\n1 1 1\n1 1 1\n2 1 1\n') == 'NO'
    assert solve('3 3\n1 1 2\n1 2 1\n1 1 1\n1 1 2\n1 1 1\n1 1 1\n') == 'NO'
    assert solve('3 3\n1 2 3\n2 1 2\n1 2 1\n1 2 3\n2 3 2\n1 2 1\n') == 'NO'
    assert solve('1 4\n5 6 7 8\n5 1 1 8\n') == 'NO'
    assert solve('4 4\n1 1 1 1\n1 1 1 1\n1 1 1 1\n2 1 1 1\n1 1 1 2\n1 1 2 1\n1 1 1 1\n1 1 1 1\n') == 'NO'
    assert solve('2 2\n4 4\n4 4\n4 4\n3 4\n') == 'NO'
    assert solve('3 3\n1 1 4\n1 1 1\n1 1 1\n1 1 3\n1 2 1\n1 1 1\n') == 'NO'
    assert solve('5 5\n1 1 1 1 3\n1 1 1 3 1\n1 1 3 1 1\n1 2 1 1 1\n2 1 1 1 1\n1 1 1 1 3\n1 1 1 3 1\n1 1 2 1 1\n1 2 1 1 1\n2 1 1 1 1\n') == 'NO'
    assert solve('3 3\n1 1 3\n1 3 1\n4 1 1\n1 1 3\n1 4 1\n4 1 1\n') == 'NO'
    assert solve('3 3\n1 1 1\n2 2 2\n1 1 1\n1 1 1\n2 2 2\n2 1 1\n') == 'NO'
    print('OK')

if __name__ == '__main__':
    main()
