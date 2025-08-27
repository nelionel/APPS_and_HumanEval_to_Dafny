import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 2 3\n1 3\n1 2 3\n') == '6\n'
    assert solve('4 3 4\n1 2 3\n1 10 100 1000\n') == '1000\n'
    assert solve('5 1 5\n0\n3 3 3 3 3\n') == '-1\n'
    assert solve('7 4 3\n2 4 5 6\n3 14 15\n') == '-1\n'
    assert solve('1 0 1\n\n1000000\n') == '1000000\n'
    assert solve('1 1 1\n0\n1000\n') == '-1\n'
    assert solve('3 2 3\n1 2\n1 1 1000000\n') == '1000000\n'
    assert solve('3 0 3\n\n333 500 1001\n') == '999\n'
    assert solve('3 0 3\n\n334 500 1001\n') == '1000\n'
    assert solve('6 2 3\n2 3\n1 1 3\n') == '9\n'
    assert solve('9 4 3\n3 4 7 8\n1 1 1\n') == '4\n'
    assert solve('11 4 6\n3 4 5 6\n1000000 1000000 1000000 1000000 1000000 1\n') == '3\n'
    assert solve('1000000 0 1\n\n999999\n') == '999999000000\n'
    assert solve('1000000 0 1\n\n1000000\n') == '1000000000000\n'
    assert solve('2 1 2\n1\n1 2\n') == '2\n'
    assert solve('2 1 1\n1\n1\n') == '-1\n'
    assert solve('4 1 3\n3\n3 2 9\n') == '4\n'
    assert solve('3 1 2\n1\n8 61\n') == '122\n'
    assert solve('20 2 10\n9 16\n109 58 165 715 341 620 574 732 653 675\n') == '638\n'
    assert solve('4 0 4\n\n1 4 4 3\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
