import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 2\n2 3\n3 4\n') == 'Yes\n1\n1 4\n'
    assert solve('6\n1 2\n2 3\n3 4\n2 5\n3 6\n') == 'No\n'
    assert solve('5\n1 2\n1 3\n1 4\n1 5\n') == 'Yes\n4\n1 2\n1 3\n1 4\n1 5\n'
    assert solve('2\n1 2\n') == 'Yes\n1\n1 2\n'
    assert solve('8\n1 2\n1 3\n1 4\n1 8\n7 8\n6 8\n5 8\n') == 'No\n'
    assert solve('9\n1 2\n1 3\n1 4\n1 5\n1 6\n6 7\n7 8\n7 9\n') == 'No\n'
    assert solve('3\n2 3\n1 2\n') == 'Yes\n1\n1 3\n'
    print('OK')

if __name__ == '__main__':
    main()
