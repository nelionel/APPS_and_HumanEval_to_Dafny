import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3\n1 2 B\n3 1 R\n3 2 B\n') == '1\n2 \n'
    assert solve('6 5\n1 3 R\n2 3 R\n3 4 B\n4 5 R\n4 6 R\n') == '2\n3 4 \n'
    assert solve('4 5\n1 2 R\n1 3 R\n2 3 B\n3 4 B\n1 4 B\n') == '-1\n'
    assert solve('6 6\n1 2 R\n1 3 R\n2 3 R\n4 5 B\n4 6 B\n5 6 B\n') == '-1\n'
    assert solve('3 3\n1 2 R\n1 3 R\n2 3 R\n') == '0\n\n'
    assert solve('11 7\n1 2 B\n1 3 R\n3 2 R\n4 5 R\n6 7 R\n8 9 R\n10 11 R\n') == '5\n3 4 6 8 10 \n'
    assert solve('2 1\n1 2 B\n') == '0\n\n'
    print('OK')

if __name__ == '__main__':
    main()
