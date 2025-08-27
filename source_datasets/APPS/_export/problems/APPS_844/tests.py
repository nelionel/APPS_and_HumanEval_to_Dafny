import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8\n11010111\n') == '4\n'
    assert solve('3\n111\n') == '0\n'
    assert solve('11\n00001000100\n') == '2\n'
    assert solve('10\n0100000000\n') == '2\n'
    assert solve('13\n0001000011010\n') == '6\n'
    assert solve('14\n00000100101011\n') == '10\n'
    assert solve('14\n01111101111111\n') == '2\n'
    assert solve('18\n110010101101111111\n') == '10\n'
    assert solve('11\n00010000011\n') == '4\n'
    assert solve('10\n1000010110\n') == '6\n'
    assert solve('15\n100000100000011\n') == '4\n'
    assert solve('18\n011010101110111101\n') == '8\n'
    assert solve('10\n0011011111\n') == '6\n'
    assert solve('3\n011\n') == '2\n'
    assert solve('14\n11111111111111\n') == '0\n'
    assert solve('65\n11001000110001001011011110111100000000101001001010101111000100010\n') == '48\n'
    assert solve('10\n0011111000\n') == '10\n'
    assert solve('13\n1110000001110\n') == '12\n'
    assert solve('3\n110\n') == '2\n'
    assert solve('4\n1110\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
