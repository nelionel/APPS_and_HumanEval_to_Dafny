import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n()\n') == '00\n'
    assert solve('4\n(())\n') == '0110\n'
    assert solve('10\n((()())())\n') == '0100001110\n'
    assert solve('20\n(())(()()())(())()()\n') == '01100111111001100000\n'
    assert solve('20\n(()()()())(()())()()\n') == '01111111100111100000\n'
    assert solve('20\n(())(())(())()(())()\n') == '01100110011000011000\n'
    assert solve('20\n()((())((()))())(())\n') == '00010011011011100110\n'
    assert solve('20\n(()((()()())()()))()\n') == '01110111111000001000\n'
    assert solve('20\n(()(((())(()))(())))\n') == '01110100110010011010\n'
    assert solve('20\n((((()(((())))()))))\n') == '01010001011010001010\n'
    assert solve('8\n((()))()\n') == '01001000\n'
    assert solve('14\n((()(()()())))\n') == '01000111111010\n'
    assert solve('12\n(()())((()))\n') == '011110010010\n'
    print('OK')

if __name__ == '__main__':
    main()
