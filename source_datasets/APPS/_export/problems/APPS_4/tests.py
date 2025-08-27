import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n11 23\n') == '2\n'
    assert solve('5\n01 07\n') == '0\n'
    assert solve('34\n09 24\n') == '3\n'
    assert solve('2\n14 37\n') == '0\n'
    assert solve('14\n19 54\n') == '9\n'
    assert solve('42\n15 44\n') == '12\n'
    assert solve('46\n02 43\n') == '1\n'
    assert solve('14\n06 41\n') == '1\n'
    assert solve('26\n04 58\n') == '26\n'
    assert solve('54\n16 47\n') == '0\n'
    assert solve('38\n20 01\n') == '3\n'
    assert solve('11\n02 05\n') == '8\n'
    assert solve('55\n22 10\n') == '5\n'
    assert solve('23\n10 08\n') == '6\n'
    assert solve('23\n23 14\n') == '9\n'
    assert solve('51\n03 27\n') == '0\n'
    assert solve('35\n15 25\n') == '13\n'
    assert solve('3\n12 15\n') == '6\n'
    assert solve('47\n00 28\n') == '3\n'
    assert solve('31\n13 34\n') == '7\n'
    print('OK')

if __name__ == '__main__':
    main()
