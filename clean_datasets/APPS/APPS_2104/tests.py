import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 8\n') == 'YES\n1 2\n3 4\n5 6\n7 8\n'
    assert solve('1 2\n') == 'YES\n1 2\n'
    assert solve('2 3\n') == 'YES\n2 3\n'
    assert solve('4 9\n') == 'YES\n4 5\n6 7\n8 9\n'
    assert solve('3 6\n') == 'YES\n3 4\n5 6\n'
    assert solve('3 12\n') == 'YES\n3 4\n5 6\n7 8\n9 10\n11 12\n'
    assert solve('2 7\n') == 'YES\n2 3\n4 5\n6 7\n'
    print('OK')

if __name__ == '__main__':
    main()
