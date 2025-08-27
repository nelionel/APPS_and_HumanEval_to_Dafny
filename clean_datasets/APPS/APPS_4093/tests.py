import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 100\n2 2\n5 5\n2 1000000000\n1000000000 1000000000\n') == '0\n2\n10\n1000000000\n2000000000\n'
    assert solve('1\n54 33\n') == '66\n'
    assert solve('1\n9021 10000\n') == '20000\n'
    assert solve('1\n53 5\n') == '10\n'
    assert solve('1\n1001 1\n') == '2\n'
    assert solve('2\n12345 12345\n12345 12345\n') == '24690\n24690\n'
    assert solve('2\n12345 12345\n1 1\n') == '24690\n0\n'
    assert solve('1\n9021 100\n') == '200\n'
    assert solve('1\n53 100\n') == '200\n'
    assert solve('1\n9021 5\n') == '10\n'
    assert solve('1\n9021 222\n') == '444\n'
    assert solve('1\n9022 222\n') == '444\n'
    assert solve('1\n103 1\n') == '2\n'
    assert solve('1\n9041 222\n') == '444\n'
    assert solve('1\n165 165\n') == '330\n'
    assert solve('1\n165 1000\n') == '2000\n'
    assert solve('1\n9210 10000\n') == '20000\n'
    assert solve('1\n60 2\n') == '4\n'
    assert solve('1\n103 5\n') == '10\n'
    assert solve('1\n153 2\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
