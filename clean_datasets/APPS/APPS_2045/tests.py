import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\nI want to order pizza\n') == 'Iwantorderpizza'
    assert solve('5\nsample please ease in out\n') == 'sampleaseinout'
    assert solve('5\n1101 1001 001001 101 010\n') == '1101001001010'
    assert solve('4\nX XtS XtS XtSo4P0Mhj\n') == 'XtSo4P0Mhj'
    assert solve('3\nU Ur Ur0d0\n') == 'Ur0d0'
    assert solve('1\n6\n') == '6'
    assert solve('9\nM M5 M5D M5DAYBl0r6gmttCTR M5DAYBl0r6gmttCTRoKdM9EFrX22qBZpAc M5DAYBl0r6gmttCTRoKdM9EFrX22qBZpAczv7fKrVhg0xe M5DAYBl0r6gmttCTRoKdM9EFrX22qBZpAczv7fKrVhg0xe09re M5DAYBl0r6gmttCTRoKdM9EFrX22qBZpAczv7fKrVhg0xe09re M5DAYBl0r6gmttCTRoKdM9EFrX22qBZpAczv7fKrVhg0xe09re\n') == 'M5DAYBl0r6gmttCTRoKdM9EFrX22qBZpAczv7fKrVhg0xe09re'
    assert solve('2\nGZOVAULTKS YRLKUYAEKR\n') == 'GZOVAULTKSYRLKUYAEKR'
    print('OK')

if __name__ == '__main__':
    main()
