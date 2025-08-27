import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 3\n1\n3\n1\n1\n2\n') == '4\n'
    assert solve('10 3\n2\n1\n3\n2\n3\n3\n1\n3\n1\n2\n') == '9\n'
    assert solve('1 1\n1\n') == '1\n'
    assert solve('10 10\n1\n9\n7\n6\n2\n4\n7\n8\n1\n3\n') == '7\n'
    assert solve('1 1000\n548\n') == '1\n'
    assert solve('8 3\n1\n1\n1\n2\n2\n2\n3\n3\n') == '7\n'
    assert solve('15 5\n1\n1\n1\n2\n2\n2\n3\n3\n3\n4\n4\n4\n5\n5\n5\n') == '13\n'
    assert solve('3 1000\n1000\n1000\n1000\n') == '3\n'
    assert solve('20 4\n1\n1\n1\n1\n1\n2\n2\n2\n2\n2\n3\n3\n3\n3\n3\n4\n4\n4\n4\n4\n') == '18\n'
    assert solve('4 5\n5\n5\n5\n4\n') == '3\n'
    assert solve('14 4\n1\n1\n1\n1\n1\n2\n2\n2\n2\n2\n3\n3\n4\n4\n') == '13\n'
    assert solve('16 4\n1\n1\n1\n1\n1\n2\n2\n2\n2\n2\n3\n3\n3\n3\n4\n4\n') == '15\n'
    assert solve('16 6\n1\n1\n1\n2\n2\n2\n3\n3\n3\n4\n4\n4\n5\n5\n6\n6\n') == '14\n'
    assert solve('12 4\n1\n1\n1\n2\n2\n2\n3\n3\n3\n4\n4\n4\n') == '10\n'
    print('OK')

if __name__ == '__main__':
    main()
