import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 8 2\n') == '3\n4\n7\n8\n'
    assert solve('4 8 3\n') == '4\n5\n6\n7\n8\n'
    assert solve('2 9 100\n') == '2\n3\n4\n5\n6\n7\n8\n9\n'
    print('OK')

if __name__ == '__main__':
    main()
