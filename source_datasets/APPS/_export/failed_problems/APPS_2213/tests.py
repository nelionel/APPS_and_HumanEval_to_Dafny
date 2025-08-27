import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 5 0\n1 3 2 5 4\n1 4 3 2 5\n') == '3\n2 4\n2 3\n4 5\n'
    assert solve('3 2 1\n1 2\n2 3\n3 4\n') == '1\n2 1\n'
    assert solve('2 5 0\n836096 600367 472071 200387 79763\n714679 505282 233544 157810 152591\n') == '10\n1 2\n1 3\n1 4\n1 5\n2 3\n2 4\n2 5\n3 4\n3 5\n4 5\n'
    assert solve('2 5 1\n331081 525217 574775 753333 840639\n225591 347017 538639 620341 994088\n') == '10\n2 1\n3 1\n4 1\n5 1\n3 2\n4 2\n5 2\n4 3\n5 3\n5 4\n'
    assert solve('1 1 0\n1\n') == '0\n'
    assert solve('1 1 1\n1\n') == '0\n'
    assert solve('2 1 0\n1\n2\n') == '0\n'
    assert solve('1 2 1\n2 1\n') == '1\n2 1\n'
    assert solve('2 2 0\n2 1\n3 1\n') == '1\n1 2\n'
    assert solve('2 2 0\n2 1\n1 3\n') == '1\n1 2\n'
    assert solve('2 2 1\n2 1\n3 1\n') == '1\n2 1\n'
    print('OK')

if __name__ == '__main__':
    main()
