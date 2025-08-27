import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n3 5\n1 4\n2 4\n1 5\n2 3\n') == '3 2 4 1 5 \n'
    assert solve('3\n2 3\n3 1\n1 2\n') == '3 1 2 \n'
    assert solve('3\n3 2\n3 1\n1 2\n') == '2 1 3 \n'
    assert solve('4\n3 2\n4 3\n4 1\n2 1\n') == '3 4 1 2 \n'
    assert solve('5\n4 2\n5 3\n1 5\n2 3\n4 1\n') == '2 3 5 1 4 \n'
    assert solve('6\n2 4\n5 3\n1 6\n2 5\n3 6\n4 1\n') == '2 5 3 6 1 4 \n'
    assert solve('7\n2 3\n6 3\n7 6\n5 1\n1 2\n7 4\n5 4\n') == '3 6 7 4 5 1 2 \n'
    assert solve('8\n8 5\n8 1\n6 4\n2 6\n7 3\n2 1\n4 3\n7 5\n') == '5 7 3 4 6 2 1 8 \n'
    assert solve('3\n2 3\n3 1\n2 1\n') == '3 1 2 \n'
    assert solve('3\n3 2\n1 3\n1 2\n') == '2 1 3 \n'
    assert solve('3\n2 3\n1 3\n2 1\n') == '3 1 2 \n'
    assert solve('4\n2 3\n3 4\n4 1\n1 2\n') == '3 4 1 2 \n'
    print('OK')

if __name__ == '__main__':
    main()
