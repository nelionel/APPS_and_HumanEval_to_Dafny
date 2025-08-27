import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\nRB\n') == 'G\n'
    assert solve('3\nGRG\n') == 'BR\n'
    assert solve('5\nBBBBB\n') == 'B\n'
    assert solve('1\nR\n') == 'R\n'
    assert solve('200\nBBRGRRBBRGGGBGBGBGRRGRGRGRBGRGRRBBGRGBGRRGRRRGGBBRGBGBGBRBBBBBBBGGBRGGRRRGGRGBGBGGBRRRRBRRRBRBBGGBGBRGRGBBBBGGBGBBBGBGRRBRRRGBGGBBBRBGRBRRGGGRRGBBBGBGRRRRRRGGRGRGBBBRGGGBGGGBRBBRRGBGRGRBRRRBRBGRGGBRBB\n') == 'BGR\n'
    assert solve('101\nRRRRRRRRRRRRRRRRRRRBRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRR\n') == 'BG\n'
    assert solve('7\nBBBGBRG\n') == 'BGR\n'
    assert solve('5\nGRRGR\n') == 'BGR\n'
    assert solve('3\nGBR\n') == 'BGR\n'
    assert solve('1\nB\n') == 'B\n'
    assert solve('2\nBB\n') == 'B\n'
    assert solve('1\nG\n') == 'G\n'
    assert solve('2\nBG\n') == 'R\n'
    assert solve('3\nBGB\n') == 'GR\n'
    assert solve('2\nGG\n') == 'G\n'
    assert solve('3\nGBG\n') == 'BR\n'
    assert solve('4\nBGBG\n') == 'BGR\n'
    assert solve('1\nR\n') == 'R\n'
    assert solve('2\nBR\n') == 'G\n'
    assert solve('3\nBRB\n') == 'GR\n'
    print('OK')

if __name__ == '__main__':
    main()
