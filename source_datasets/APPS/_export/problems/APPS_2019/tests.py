import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n01\n1111\n0011\n') == 'DA\nNET\nNET\n'
    assert solve('1\n1111111111\n') == 'NET\n'
    assert solve('1\n11111111111\n') == 'NET\n'
    assert solve('2\n11111111111\n11111111111\n') == 'NET\nNET\n'
    assert solve('1\n00000000000\n') == 'NET\n'
    assert solve('1\n1\n') == 'NET\n'
    assert solve('1\n111111111111111110000000000000000\n') == 'NET\n'
    assert solve('1\n0\n') == 'NET\n'
    print('OK')

if __name__ == '__main__':
    main()
