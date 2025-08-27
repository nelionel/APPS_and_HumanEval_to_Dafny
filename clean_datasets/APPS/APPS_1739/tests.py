import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2\n2 2\n') == '8\n'
    assert solve('3 3\n1 2 3\n') == '27\n'
    assert solve('2 2\n29 29\n') == '73741817\n'
    assert solve('4 5\n0 0 0 0\n') == '1\n'
    assert solve('1 2\n1000000000\n') == '1\n'
    assert solve('26 2\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 2 2\n') == '8\n'
    assert solve('26 7\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 2 2\n') == '49\n'
    assert solve('3 2\n0 1 1\n') == '4\n'
    assert solve('1 127\n1000000000\n') == '1\n'
    assert solve('1 800000011\n800000011\n') == '1\n'
    assert solve('1 800000011\n999999999\n') == '1\n'
    assert solve('3 3\n1 1 1\n') == '27\n'
    print('OK')

if __name__ == '__main__':
    main()
