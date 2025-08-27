import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 3\n1 2\n2 3\n3 4\n') == '6\n'
    assert solve('5 4\n1 2\n1 3\n1 4\n4 5\n') == '48\n'
    assert solve('16 22\n12 1\n3 1\n4 16\n7 12\n6 2\n2 15\n5 16\n14 16\n10 11\n3 10\n3 13\n8 6\n16 8\n9 12\n4 3\n') == '271414432\n'
    print('OK')

if __name__ == '__main__':
    main()
