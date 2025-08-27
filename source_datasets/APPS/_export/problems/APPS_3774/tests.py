import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2\n') == '0'
    assert solve('3 3\n') == '8'
    assert solve('1 4\n') == '2'
    assert solve('1 6\n') == '6'
    assert solve('7 1\n') == '6'
    assert solve('7 2\n') == '12'
    assert solve('2 3\n') == '4'
    assert solve('2 5\n') == '10'
    assert solve('4 3\n') == '12'
    assert solve('5 5\n') == '24'
    assert solve('233 233\n') == '54288'
    assert solve('1000000000 1000000000\n') == '1000000000000000000'
    assert solve('1 1\n') == '0'
    assert solve('2 1\n') == '0'
    assert solve('3 1\n') == '0'
    assert solve('1 8\n') == '6'
    assert solve('9 1\n') == '6'
    assert solve('1 10\n') == '8'
    assert solve('1 74074073\n') == '74074072'
    assert solve('666666666 1\n') == '666666666'
    print('OK')

if __name__ == '__main__':
    main()
