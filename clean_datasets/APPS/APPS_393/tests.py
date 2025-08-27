import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n101\n') == 'Yes\n'
    assert solve('4\n1011\n') == 'No\n'
    assert solve('5\n10001\n') == 'No\n'
    assert solve('1\n0\n') == 'No\n'
    assert solve('1\n1\n') == 'Yes\n'
    assert solve('100\n0101001010101001010010010101001010100101001001001010010101010010101001001010101001001001010100101010\n') == 'Yes\n'
    assert solve('4\n0100\n') == 'No\n'
    assert solve('42\n011000100101001001101011011010100010011010\n') == 'No\n'
    assert solve('3\n001\n') == 'No\n'
    assert solve('64\n1001001010010010100101010010010100100101001001001001010100101001\n') == 'Yes\n'
    assert solve('3\n111\n') == 'No\n'
    assert solve('4\n0000\n') == 'No\n'
    assert solve('4\n0001\n') == 'No\n'
    assert solve('4\n0010\n') == 'No\n'
    assert solve('4\n0011\n') == 'No\n'
    assert solve('4\n0101\n') == 'Yes\n'
    assert solve('4\n0110\n') == 'No\n'
    assert solve('4\n0111\n') == 'No\n'
    assert solve('4\n1000\n') == 'No\n'
    assert solve('4\n1001\n') == 'Yes\n'
    print('OK')

if __name__ == '__main__':
    main()
