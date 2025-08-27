import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 2\n1 3\n') == '2\n1\n1\n'
    assert solve('2\n1 2\n') == '1\n1\n'
    assert solve('5\n1 2\n2 3\n3 4\n3 5\n') == '2\n8\n12\n3\n3\n'
    assert solve('8\n1 2\n2 3\n3 4\n3 5\n3 6\n6 7\n6 8\n') == '40\n280\n840\n120\n120\n504\n72\n72\n'
    print('OK')

if __name__ == '__main__':
    main()
