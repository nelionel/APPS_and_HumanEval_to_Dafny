import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3\n1 7\n3 2\n1 7\n') == '702\n'
    assert solve('3 2\n2 1\n2 3\n') == '-1\n'
    assert solve('3 1\n1 0\n') == '-1\n'
    assert solve('3 0\n') == '100\n'
    assert solve('1 0\n') == '0\n'
    assert solve('2 3\n2 0\n2 0\n2 0\n') == '10\n'
    assert solve('1 1\n1 9\n') == '9\n'
    assert solve('1 1\n1 0\n') == '0\n'
    assert solve('1 1\n1 1\n') == '1\n'
    assert solve('1 1\n1 3\n') == '3\n'
    assert solve('3 1\n2 1\n') == '110\n'
    assert solve('3 1\n3 4\n') == '104\n'
    assert solve('1 1\n1 9\n') == '9\n'
    assert solve('2 2\n1 9\n2 0\n') == '90\n'
    assert solve('3 3\n3 1\n2 1\n1 4\n') == '411\n'
    assert solve('1 2\n1 8\n1 4\n') == '-1\n'
    assert solve('2 1\n1 8\n') == '80\n'
    assert solve('2 1\n2 4\n') == '14\n'
    print('OK')

if __name__ == '__main__':
    main()
