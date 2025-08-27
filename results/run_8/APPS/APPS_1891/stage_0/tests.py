import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2 1 2\n1 3\n') == '6\n'
    assert solve('3 2 1 2\n1 7\n') == '8\n'
    assert solve('3 2 5 1\n7 8\n') == '12\n'
    assert solve('3 2 7 1\n7 8\n') == '15\n'
    assert solve('3 3 10000 5\n1 4 5\n') == '40\n'
    assert solve('3 3 5 10000\n1 4 5\n') == '30020\n'
    assert solve('1 1 5 6\n1\n') == '11\n'
    assert solve('5 3 10000 3241\n5 12 2\n') == '58892\n'
    assert solve('5 3 3521 10000\n5 12 2\n') == '58168\n'
    assert solve('5 1 34 241\n22\n') == '411\n'
    print('OK')

if __name__ == '__main__':
    main()
