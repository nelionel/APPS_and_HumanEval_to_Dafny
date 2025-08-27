import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 2 3 4\n4 3 2 1\n0 1 1 0\n') == '13\n'
    assert solve('7\n8 5 7 6 1 8 9\n2 7 9 5 4 3 1\n2 3 3 4 1 1 3\n') == '44\n'
    assert solve('3\n1 1 1\n1 2 1\n1 1 1\n') == '4\n'
    assert solve('7\n1 3 8 9 3 4 4\n6 0 6 6 1 8 4\n9 6 3 7 8 8 2\n') == '42\n'
    assert solve('2\n3 5\n9 8\n4 0\n') == '14\n'
    assert solve('7\n3 6 1 5 4 2 0\n9 7 3 7 2 6 0\n1 6 5 7 5 4 1\n') == '37\n'
    assert solve('1\n0\n1\n4\n') == '0\n'
    assert solve('1\n7\n1\n7\n') == '7\n'
    assert solve('8\n7 3 3 5 9 9 8 1\n8 2 6 6 0 3 8 0\n1 2 5 0 9 4 7 8\n') == '49\n'
    assert solve('6\n1 2 0 1 6 4\n0 6 1 8 9 8\n4 1 4 3 9 8\n') == '33\n'
    assert solve('1\n0\n0\n0\n') == '0\n'
    assert solve('1\n100000\n100000\n100000\n') == '100000\n'
    print('OK')

if __name__ == '__main__':
    main()
