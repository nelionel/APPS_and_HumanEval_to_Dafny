import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 3 2\n3 1 2\n') == '3\n'
    assert solve('8\n7 3 5 4 2 1 6 8\n3 8 2 5 4 6 7 1\n') == '17517\n'
    assert solve('3\n1 2 3\n1 2 3\n') == '0\n'
    assert solve('7\n4 3 5 2 7 1 6\n5 2 1 3 4 7 6\n') == '543\n'
    assert solve('5\n2 5 3 4 1\n1 4 3 5 2\n') == '30\n'
    assert solve('2\n2 1\n1 2\n') == '1\n'
    assert solve('8\n5 7 4 2 8 3 6 1\n1 7 8 4 6 2 5 3\n') == '19898\n'
    assert solve('2\n1 2\n2 1\n') == '1\n'
    assert solve('4\n4 3 2 1\n1 3 2 4\n') == '21\n'
    assert solve('3\n3 1 2\n2 1 3\n') == '2\n'
    assert solve('8\n1 2 3 4 5 6 7 8\n8 7 6 5 4 3 2 1\n') == '40319\n'
    assert solve('8\n5 6 7 8 1 2 3 4\n5 6 7 8 1 2 3 4\n') == '0\n'
    assert solve('8\n7 8 6 5 4 3 2 1\n8 1 2 3 4 5 6 7\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
