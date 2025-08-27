import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n42\n') == '10\n'
    assert solve('1\n58\n') == '0\n'
    assert solve('98765432\n23456789\n') == '23456789\n'
    assert solve('8\n88127381\n') == '149\n'
    assert solve('32\n92831989\n') == '92831989\n'
    assert solve('92831989\n25\n') == '25\n'
    assert solve('100000000\n100000000\n') == '100000000\n'
    assert solve('7\n1234\n') == '82\n'
    assert solve('1\n1\n') == '1\n'
    assert solve('1\n100000000\n') == '0\n'
    assert solve('100000000\n1\n') == '1\n'
    assert solve('1\n2\n') == '0\n'
    assert solve('2\n1\n') == '1\n'
    assert solve('2\n2\n') == '2\n'
    assert solve('2\n3\n') == '3\n'
    assert solve('2\n4\n') == '0\n'
    assert solve('2\n5\n') == '1\n'
    assert solve('25\n33554432\n') == '0\n'
    assert solve('26\n33554432\n') == '33554432\n'
    assert solve('25\n67108864\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
