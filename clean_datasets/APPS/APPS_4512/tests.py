import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('abacaba\n5\n2 1 4\n1 4 b\n1 5 b\n2 4 6\n2 1 7\n') == '3\n1\n2\n'
    assert solve('dfcbbcfeeedbaea\n15\n1 6 e\n1 4 b\n2 6 14\n1 7 b\n1 12 c\n2 6 8\n2 1 6\n1 7 c\n1 2 f\n1 10 a\n2 7 9\n1 10 a\n1 14 b\n1 1 f\n2 1 11\n') == '5\n2\n5\n2\n6\n'
    assert solve('aaab\n1\n2 4 4\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
