import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 5\nRRRRR\nRRRRR\nBBBBB\nBBBBB\nGGGGG\nGGGGG\n') == 'YES\n'
    assert solve('4 3\nBRG\nBRG\nBRG\nBRG\n') == 'YES\n'
    assert solve('6 7\nRRRGGGG\nRRRGGGG\nRRRGGGG\nRRRBBBB\nRRRBBBB\nRRRBBBB\n') == 'NO\n'
    assert solve('4 4\nRRRR\nRRRR\nBBBB\nGGGG\n') == 'NO\n'
    assert solve('1 3\nGRB\n') == 'YES\n'
    assert solve('3 1\nR\nG\nB\n') == 'YES\n'
    assert solve('4 3\nRGB\nGRB\nGRB\nGRB\n') == 'NO\n'
    assert solve('4 6\nGGRRBB\nGGRRBB\nGGRRBB\nRRGGBB\n') == 'NO\n'
    assert solve('100 3\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nRGB\nGRB\n') == 'NO\n'
    assert solve('3 100\nBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB\nGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG\nRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRG\n') == 'NO\n'
    assert solve('3 1\nR\nR\nB\n') == 'NO\n'
    assert solve('3 2\nRR\nBB\nRR\n') == 'NO\n'
    assert solve('3 2\nRR\nBG\nBG\n') == 'NO\n'
    assert solve('3 2\nBB\nRR\nBB\n') == 'NO\n'
    assert solve('3 3\nRRR\nRRR\nRRR\n') == 'NO\n'
    assert solve('3 3\nGGG\nGGG\nGGG\n') == 'NO\n'
    assert solve('1 3\nRGG\n') == 'NO\n'
    assert solve('4 3\nRGR\nRGR\nRGR\nRGR\n') == 'NO\n'
    assert solve('3 4\nRRGG\nRRGG\nBBBB\n') == 'NO\n'
    assert solve('3 3\nBRG\nBRG\nBRG\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
