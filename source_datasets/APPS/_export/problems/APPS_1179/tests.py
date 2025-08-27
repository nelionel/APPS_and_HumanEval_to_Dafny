import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2\n1 2\n') == '1\n'
    assert solve('4 5\n10 4 18 3\n') == '4\n'
    assert solve('1 1\n4\n') == '4\n'
    assert solve('2 1\n5 1\n') == '5\n'
    assert solve('2 2\n1 4\n') == '1\n'
    assert solve('2 3\n6 7\n') == '7\n'
    assert solve('3 1\n4 5 6\n') == '4\n'
    assert solve('3 2\n4 5 6\n') == '4\n'
    assert solve('3 3\n4 5 6\n') == '5\n'
    assert solve('3 4\n4 5 6\n') == '4\n'
    assert solve('3 5\n4 5 6\n') == '5\n'
    assert solve('3 6\n4 5 6\n') == '6\n'
    assert solve('4 1\n5 1000000000 999999999 12\n') == '5\n'
    assert solve('4 2\n5 1000000000 999999999 12\n') == '5\n'
    assert solve('4 3\n5 1000000000 999999999 12\n') == '1000000000\n'
    assert solve('4 4\n5 1000000000 999999999 12\n') == '5\n'
    assert solve('4 5\n5 1000000000 999999999 12\n') == '1000000000\n'
    assert solve('4 6\n5 1000000000 999999999 12\n') == '999999999\n'
    assert solve('4 7\n5 1000000000 999999999 12\n') == '5\n'
    assert solve('4 8\n5 1000000000 999999999 12\n') == '1000000000\n'
    print('OK')

if __name__ == '__main__':
    main()
