import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('01\n00111\n') == '3\n'
    assert solve('0011\n0110\n') == '2\n'
    assert solve('0\n0\n') == '0\n'
    assert solve('1\n0\n') == '1\n'
    assert solve('0\n1\n') == '1\n'
    assert solve('1\n1\n') == '0\n'
    assert solve('1001101001101110101101000\n01111000010011111111110010001101000100011110101111\n') == '321\n'
    assert solve('1110010001000101001011111\n00011011000000100001010000010100110011010001111010\n') == '316\n'
    print('OK')

if __name__ == '__main__':
    main()
