import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n3 26\n10 12\n1 4\n10 11\n1 1337\n1 1000000000\n5 26\n4 4\n2 4\n6 8\n5 6\n2 7\n') == '11\n1337\n6\n'
    assert solve('1\n1 1000000000\n1000000000 1000000000\n') == '1000000000\n'
    print('OK')

if __name__ == '__main__':
    main()
