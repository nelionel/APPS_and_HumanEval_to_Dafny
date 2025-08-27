import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 4\n1 2\n1 3\n4 2\n4 3\n') == '1 2\n'
    assert solve('3 3\n1 2\n2 3\n3 1\n') == '0 1\n'
    assert solve('3 0\n') == '3 1\n'
    assert solve('6 3\n1 2\n4 3\n6 5\n') == '2 12\n'
    assert solve('100000 0\n') == '3 166661666700000\n'
    assert solve('5 4\n1 2\n1 3\n1 4\n1 5\n') == '1 6\n'
    assert solve('6 3\n1 2\n2 3\n4 5\n') == '1 1\n'
    assert solve('5 5\n1 2\n2 3\n3 4\n4 5\n5 1\n') == '0 1\n'
    assert solve('59139 0\n') == '3 34470584559489\n'
    assert solve('9859 0\n') == '3 159667007809\n'
    assert solve('25987 0\n') == '3 2924603876545\n'
    assert solve('9411 0\n') == '3 138872935265\n'
    assert solve('25539 0\n') == '3 2775935665889\n'
    assert solve('59139 1\n10301 5892\n') == '2 59137\n'
    assert solve('9859 1\n1721 9478\n') == '2 9857\n'
    assert solve('76259 0\n') == '3 73910302948209\n'
    assert solve('92387 0\n') == '3 131421748719345\n'
    assert solve('6 4\n1 2\n2 3\n3 1\n4 5\n') == '0 1\n'
    print('OK')

if __name__ == '__main__':
    main()
