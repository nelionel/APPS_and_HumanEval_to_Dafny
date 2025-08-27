import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n2 2\n1 2\n2 2\n') == '4\n'
    assert solve('2\n10 1\n6 5\n') == '11\n'
    assert solve('3\n6 10\n3 3\n8 2\n') == '10\n'
    assert solve('4\n4 8\n10 10\n4 2\n8 2\n') == '14\n'
    assert solve('5\n7 1\n5 1\n6 1\n1 6\n6 8\n') == '14\n'
    assert solve('6\n1 3\n2 5\n4 7\n7 5\n6 8\n8 8\n') == '16\n'
    assert solve('10\n4 10\n8 7\n6 5\n2 1\n2 3\n8 8\n2 4\n2 2\n6 7\n7 9\n') == '34\n'
    assert solve('1\n1 1\n') == '1\n'
    assert solve('1\n1000 1000\n') == '1000\n'
    assert solve('42\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n1 2\n') == '83\n'
    assert solve('2\n5 5\n5 1\n') == '6\n'
    assert solve('2\n5 5\n5 5\n') == '10\n'
    assert solve('2\n1 1\n1 1\n') == '2\n'
    assert solve('2\n1 6\n7 1\n') == '7\n'
    assert solve('2\n4 3\n4 5\n') == '9\n'
    assert solve('2\n1 2\n1 3\n') == '4\n'
    assert solve('3\n2 3\n5 1\n2 1\n') == '6\n'
    assert solve('2\n2 1\n6 3\n') == '6\n'
    assert solve('3\n10 1\n4 4\n12 1\n') == '13\n'
    assert solve('2\n2 2\n10 2\n') == '10\n'
    print('OK')

if __name__ == '__main__':
    main()
