import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n2 1 3\n') == '2'
    assert solve('3\n2 2 2\n') == '2'
    assert solve('9\n44 53 51 80 5 27 74 79 94\n') == '53'
    assert solve('10\n38 82 23 37 96 4 81 60 67 86\n') == '60'
    assert solve('10\n58 26 77 15 53 81 68 48 22 65\n') == '53'
    assert solve('1\n124\n') == '124'
    assert solve('2\n2 1\n') == '1'
    assert solve('3\n1 1 1000\n') == '1'
    assert solve('2\n322 322\n') == '322'
    assert solve('3\n9 92 12\n') == '12'
    assert solve('3\n1 2 2\n') == '2'
    print('OK')

if __name__ == '__main__':
    main()
