import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1\n2\n1\n3\n3\n102\n4\n2069\n') == '2\n1\n1\n2\n'
    assert solve('2\n3\n212\n2\n11\n') == '2\n1\n'
    assert solve('1\n33\n200000000000000000000000000000022\n') == '2\n'
    assert solve('1\n3\n101\n') == '1\n'
    assert solve('1\n3\n999\n') == '1\n'
    assert solve('1\n2\n11\n') == '1\n'
    assert solve('1\n3\n212\n') == '2\n'
    assert solve('1\n3\n222\n') == '2\n'
    assert solve('1\n2\n21\n') == '1\n'
    assert solve('1\n4\n1212\n') == '2\n'
    assert solve('4\n1\n2\n1\n3\n4\n2068\n4\n2069\n') == '2\n1\n2\n2\n'
    assert solve('1\n4\n2121\n') == '1\n'
    assert solve('1\n4\n1101\n') == '1\n'
    assert solve('1\n3\n224\n') == '2\n'
    assert solve('1\n4\n2323\n') == '1\n'
    assert solve('1\n5\n21212\n') == '2\n'
    assert solve('1\n2\n13\n') == '1\n'
    assert solve('1\n4\n2169\n') == '1\n'
    assert solve('1\n2\n15\n') == '1\n'
    assert solve('1\n5\n15293\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
