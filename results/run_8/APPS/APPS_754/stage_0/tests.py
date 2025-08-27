import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\nRRG\n') == '1\n'
    assert solve('5\nRRRRR\n') == '4\n'
    assert solve('4\nBRBG\n') == '0\n'
    assert solve('1\nB\n') == '0\n'
    assert solve('2\nBG\n') == '0\n'
    assert solve('3\nBGB\n') == '0\n'
    assert solve('4\nRBBR\n') == '1\n'
    assert solve('5\nRGGBG\n') == '1\n'
    assert solve('10\nGGBRBRGGRB\n') == '2\n'
    assert solve('50\nGRBGGRBRGRBGGBBBBBGGGBBBBRBRGBRRBRGBBBRBBRRGBGGGRB\n') == '18\n'
    assert solve('15\nBRRBRGGBBRRRRGR\n') == '6\n'
    assert solve('20\nRRGBBRBRGRGBBGGRGRRR\n') == '6\n'
    assert solve('25\nBBGBGRBGGBRRBGRRBGGBBRBRB\n') == '6\n'
    assert solve('30\nGRGGGBGGRGBGGRGRBGBGBRRRRRRGRB\n') == '9\n'
    assert solve('35\nGBBGBRGBBGGRBBGBRRGGRRRRRRRBRBBRRGB\n') == '14\n'
    assert solve('40\nGBBRRGBGGGRGGGRRRRBRBGGBBGGGBGBBBBBRGGGG\n') == '20\n'
    assert solve('45\nGGGBBRBBRRGRBBGGBGRBRGGBRBRGBRRGBGRRBGRGRBRRG\n') == '11\n'
    assert solve('50\nRBGGBGGRBGRBBBGBBGRBBBGGGRBBBGBBBGRGGBGGBRBGBGRRGG\n') == '17\n'
    assert solve('50\nGGGBBRGGGGGRRGGRBGGRGBBRBRRBGRGBBBGBRBGRGBBGRGGBRB\n') == '16\n'
    assert solve('50\nGBGRGRRBRRRRRGGBBGBRRRBBBRBBBRRGRBBRGBRBGGRGRBBGGG\n') == '19\n'
    print('OK')

if __name__ == '__main__':
    main()
