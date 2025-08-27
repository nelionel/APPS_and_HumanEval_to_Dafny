import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2\n2 3\n3 5\n') == '3\n'
    assert solve('3 2\n1 2 3\n3 4\n') == '4\n'
    assert solve('3 2\n4 5 6\n1 2\n') == '0\n'
    assert solve('10 10\n23 100 38 38 73 54 59 69 44 86\n100 100 100 100 100 100 100 100 100 100\n') == '416\n'
    assert solve('1 1\n401114\n998223974\n') == '997822860\n'
    assert solve('1 1\n100\n4\n') == '0\n'
    assert solve('1 1\n100\n183299\n') == '183199\n'
    assert solve('1 1\n999999999\n1000000000\n') == '1\n'
    assert solve('1 1\n1000000000\n1000000000\n') == '0\n'
    assert solve('1 1\n1\n2\n') == '1\n'
    assert solve('1 1\n1\n1\n') == '0\n'
    assert solve('1 1\n2\n1\n') == '0\n'
    assert solve('1 1\n1\n2\n') == '1\n'
    assert solve('1 1\n1\n3\n') == '2\n'
    assert solve('1 2\n1\n2 2\n') == '1\n'
    assert solve('2 1\n2 2\n3\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
