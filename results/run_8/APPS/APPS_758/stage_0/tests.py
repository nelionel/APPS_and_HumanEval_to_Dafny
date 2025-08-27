import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\nRBR\n') == '2\n'
    assert solve('4\nRBBR\n') == '6\n'
    assert solve('5\nRBBRR\n') == '6\n'
    assert solve('5\nRBRBR\n') == '10\n'
    assert solve('10\nRRBRRBBRRR\n') == '100\n'
    assert solve('10\nBRBRRRRRRR\n') == '5\n'
    assert solve('10\nBRRRRRRRRR\n') == '1\n'
    assert solve('20\nBRBRRRRRRRRRRRRRRRRR\n') == '5\n'
    assert solve('30\nRRBBBBBBBBBBBBBBBBBBBBBBBBBBBB\n') == '1073741820\n'
    assert solve('50\nBRRRBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB\n') == '1125899906842609\n'
    assert solve('20\nRRRBRBBBBBRRRRRRRRRR\n') == '1000\n'
    assert solve('20\nRRBRBBBBBRRRRRRRRRRR\n') == '500\n'
    assert solve('1\nR\n') == '0\n'
    assert solve('1\nB\n') == '1\n'
    assert solve('2\nRR\n') == '0\n'
    assert solve('2\nBR\n') == '1\n'
    assert solve('50\nRRRRRRRRRRBBBBBBRRBBRRRBRRBBBRRRRRRRRRRRRRRRRRRRRR\n') == '479001600\n'
    assert solve('50\nRBRRRRRBRBRRBBBBBBRRRBRRRRRBBBRRBRRRRRBBBRRRRRRRRR\n') == '1929382195842\n'
    assert solve('48\nRBRBRRRRBRBRRBRRRRRRRBBBRRBRBRRRBBRRRRRRRRRRRRRR\n') == '13235135754\n'
    assert solve('30\nRRRRRRRRRRRRRRRRRRRRRRRRRRRRRR\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
