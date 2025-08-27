import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 2 1\n1 2\n2 3\n') == '5\n4\n0\n'
    assert solve('1\n1\n') == '1\n'
    assert solve('2\n1 2\n1 2\n') == '2\n2\n'
    assert solve('5\n1 2 3 4 5\n1 2\n2 3\n3 4\n3 5\n') == '5\n8\n10\n5\n5\n'
    assert solve('8\n2 7 2 5 4 1 7 5\n3 1\n1 2\n2 7\n4 5\n5 6\n6 8\n7 8\n') == '18\n15\n0\n14\n23\n0\n23\n0\n'
    print('OK')

if __name__ == '__main__':
    main()
