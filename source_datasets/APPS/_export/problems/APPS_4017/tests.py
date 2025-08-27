import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n2 5 1 2 2\n') == '3\n1 4 5 \n'
    assert solve('4\n8 3 5 2\n') == '2\n1 4 \n'
    assert solve('5\n2 1 2 4 3\n') == '0\n\n'
    assert solve('2\n4 5\n') == '0\n\n'
    assert solve('2\n2 2\n') == '0\n\n'
    assert solve('3\n4 4 4\n') == '3\n1 2 3 \n'
    assert solve('2\n1 1\n') == '0\n\n'
    assert solve('3\n8 1 8\n') == '1\n2 \n'
    assert solve('3\n1 1 1\n') == '3\n1 2 3 \n'
    assert solve('3\n5 5 5\n') == '3\n1 2 3 \n'
    assert solve('4\n2 2 4 4\n') == '2\n3 4 \n'
    assert solve('5\n5 5 1 2 2\n') == '2\n1 2 \n'
    assert solve('4\n2 1000000 1000000 14\n') == '0\n\n'
    assert solve('3\n3 3 3\n') == '3\n1 2 3 \n'
    assert solve('5\n1 2 2 5 5\n') == '2\n4 5 \n'
    assert solve('3\n1 2 5\n') == '0\n\n'
    assert solve('4\n3 3 2 1\n') == '2\n1 2 \n'
    assert solve('4\n1 2 3 4\n') == '2\n2 4 \n'
    assert solve('4\n4 4 2 2\n') == '2\n1 2 \n'
    assert solve('3\n2 2 2\n') == '3\n1 2 3 \n'
    print('OK')

if __name__ == '__main__':
    main()
