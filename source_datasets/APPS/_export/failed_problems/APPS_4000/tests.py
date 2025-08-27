import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8\n1 2\n2 3\n3 4\n4 5\n4 6\n3 7\n3 8\n') == '5\n1 8 6\n'
    assert solve('5\n3 2\n3 5\n2 4\n1 3\n') == '4\n5 1 4\n'
    assert solve('4\n1 2\n2 3\n3 4\n') == '3 \n1 2 4\n'
    assert solve('6\n1 2\n1 3\n2 4\n2 5\n3 6\n') == '5\n5 4 6\n'
    assert solve('4\n4 3\n3 1\n1 2\n') == '3 \n2 1 4\n'
    assert solve('3\n1 2\n1 3\n') == '2 \n2 1 3\n'
    assert solve('3\n1 2\n1 3\n') == '2 \n2 1 3\n'
    assert solve('3\n3 1\n1 2\n') == '2 \n2 1 3\n'
    assert solve('3\n1 3\n1 2\n') == '2 \n2 1 3\n'
    assert solve('3\n1 2\n1 3\n') == '2 \n2 1 3\n'
    assert solve('3\n1 2\n1 3\n') == '2 \n2 1 3\n'
    assert solve('3\n3 1\n3 2\n') == '2 \n1 3 2\n'
    assert solve('3\n1 3\n2 1\n') == '2 \n2 1 3\n'
    assert solve('3\n1 3\n1 2\n') == '2 \n2 1 3\n'
    assert solve('3\n3 1\n2 1\n') == '2 \n2 1 3\n'
    assert solve('3\n1 2\n1 3\n') == '2 \n2 1 3\n'
    assert solve('3\n2 1\n3 1\n') == '2 \n2 1 3\n'
    assert solve('3\n2 3\n3 1\n') == '2 \n1 3 2\n'
    assert solve('3\n1 3\n3 2\n') == '2 \n1 3 2\n'
    assert solve('3\n1 3\n1 2\n') == '2 \n2 1 3\n'
    print('OK')

if __name__ == '__main__':
    main()
