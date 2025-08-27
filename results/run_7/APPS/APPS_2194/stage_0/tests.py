import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 3\n7 4 9 9\n1 2 8\n3 1\n4 2 4\n') == '24\n'
    assert solve('3 8\n7 0 8 8 7 1 5 2\n4 3 7\n2 1\n3 2\n4 1 6\n2 3\n1 5 16\n4 8 8\n3 0\n') == '29\n22\n1\n'
    assert solve('0 1\n102372403\n4 1 1\n') == '102372403\n'
    assert solve('0 2\n394521962\n4 1 1\n2 0\n') == '394521962\n'
    assert solve('1 1\n765529946 133384866\n4 1 2\n') == '898914812\n'
    assert solve('2 1\n170229564 772959316 149804289 584342409\n4 2 4\n') == '1507106014\n'
    print('OK')

if __name__ == '__main__':
    main()
