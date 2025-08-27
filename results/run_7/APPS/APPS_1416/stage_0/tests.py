import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 4\n1 1 1 1\n') == '3.0000000000\n'
    assert solve('3 18\n4 4 4 2 2 2\n') == '18.0000000000\n'
    assert solve('1 5\n2 3\n') == '4.5000000000\n'
    assert solve('1 1\n1000000000 1000000000\n') == '1.0000000000\n'
    assert solve('4 1000000000\n1 1 1 1 1 1 1 1\n') == '6.0000000000\n'
    assert solve('4 1000000000\n1 1 1 1 2 2 2 2\n') == '12.0000000000\n'
    assert solve('4 1\n3 3 3 3 4 4 4 4\n') == '1.0000000000\n'
    assert solve('2 19\n3 3 5 5\n') == '15.0000000000\n'
    assert solve('3 31\n3 3 3 5 5 5\n') == '22.5000000000\n'
    assert solve('5 15\n2 3 4 1 2 4 5 3 5 10\n') == '15.0000000000\n'
    assert solve('5 14\n2 3 4 1 2 4 5 3 5 10\n') == '14.0000000000\n'
    assert solve('5 16\n2 3 4 1 2 4 5 3 5 10\n') == '15.0000000000\n'
    assert solve('1 100\n1 200\n') == '3.0000000000\n'
    assert solve('1 1\n1 1\n') == '1.0000000000\n'
    assert solve('2 1000000000\n1 1 1 100\n') == '3.0000000000\n'
    assert solve('4 30\n3 3 3 3 4 5 6 7\n') == '24.0000000000\n'
    assert solve('2 100\n1 1 1 10\n') == '3.0000000000\n'
    assert solve('3 18\n1 1 1 1 1 5\n') == '4.5000000000\n'
    print('OK')

if __name__ == '__main__':
    main()
