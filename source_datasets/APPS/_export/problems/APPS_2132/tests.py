import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('11\n1 100\n3 70\n4\n2\n3 120\n5\n3 120\n6\n1 150\n4\n3 300\n') == '2\n'
    assert solve('5\n1 100\n3 200\n2\n4\n5\n') == '0\n'
    assert solve('7\n1 20\n2\n6\n4\n6\n6\n2\n') == '2\n'
    assert solve('1\n1 100\n') == '0\n'
    assert solve('2\n1 100\n2\n') == '0\n'
    assert solve('10\n1 37\n6\n5\n2\n5\n6\n5\n2\n4\n2\n') == '2\n'
    assert solve('10\n1 5\n4\n5\n4\n1 21\n6\n1 10\n1 1\n2\n3 1\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
