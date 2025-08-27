import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 G\n5 R\n10 B\n15 G\n') == '23\n'
    assert solve('4\n1 G\n2 R\n3 B\n10 G\n') == '12\n'
    assert solve('4\n1 G\n123123 R\n987987987 B\n1000000000 G\n') == '1012135134\n'
    assert solve('1\n3 R\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
