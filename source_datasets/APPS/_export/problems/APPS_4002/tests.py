import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 4 3\n1 2 3 4\n5 2 2 2\n7 1 1 4\n') == '24\n'
    assert solve('5 5 4\n1 2 4 2 1\n3 5 1 2 4\n1 5 7 1 2\n3 8 7 1 2\n8 4 7 1 6\n') == '56\n'
    assert solve('1 1 2\n1\n') == '0\n'
    assert solve('1 1 2\n70\n') == '0\n'
    assert solve('1 2 3\n3 2\n') == '3\n'
    assert solve('1 2 3\n3 3\n') == '3\n'
    assert solve('2 1 2\n1\n1\n') == '0\n'
    assert solve('2 1 3\n69\n69\n') == '0\n'
    assert solve('4 2 49\n16 42\n58 37\n2 17\n40 61\n') == '98\n'
    assert solve('2 2 5\n1 3\n3 1\n') == '0\n'
    assert solve('2 2 8\n7 7\n7 7\n') == '0\n'
    assert solve('5 2 5\n1 1\n1 1\n1 1\n1 1\n1 1\n') == '5\n'
    assert solve('3 3 70\n1 1 1\n1 1 1\n1 1 1\n') == '0\n'
    assert solve('2 2 3\n1 7\n1 7\n') == '0\n'
    assert solve('1 2 4\n70 1\n') == '0\n'
    assert solve('2 2 3\n2 2\n2 2\n') == '0\n'
    assert solve('2 2 5\n1 6\n6 6\n') == '0\n'
    assert solve('1 2 3\n10 10\n') == '0\n'
    assert solve('1 2 2\n3 3\n') == '0\n'
    assert solve('3 4 19\n10 10 1 1\n10 10 1 1\n10 10 1 1\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
