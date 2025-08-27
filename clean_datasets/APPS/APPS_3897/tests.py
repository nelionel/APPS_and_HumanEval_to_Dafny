import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n15\n') == '1\n'
    assert solve('3\n1 1 2\n') == '3\n'
    assert solve('2\n5 7\n') == '4\n'
    assert solve('2\n5 10\n') == '6\n'
    assert solve('3\n1 30 1\n') == '27\n'
    assert solve('2\n1000000000 1000000000\n') == '361\n'
    assert solve('1\n1\n') == '1\n'
    assert solve('3\n1 1 1\n') == '1\n'
    assert solve('2\n1 2\n') == '2\n'
    assert solve('2\n1 6\n') == '4\n'
    assert solve('3\n8 10 8\n') == '108\n'
    assert solve('5\n14 67 15 28 21\n') == '459375\n'
    assert solve('8\n836 13 77 218 743 530 404 741\n') == '544714485\n'
    assert solve('10\n6295 3400 4042 2769 3673 264 5932 4977 1776 5637\n') == '928377494\n'
    assert solve('23\n77 12 25 7 44 75 80 92 49 77 56 93 59 45 45 39 86 83 99 91 4 70 83\n') == '247701073\n'
    assert solve('1\n111546435\n') == '1\n'
    assert solve('7\n111546435 58642669 600662303 167375713 371700317 33984931 89809099\n') == '25706464\n'
    assert solve('19\n371700317 12112039 167375713 7262011 21093827 89809099 600662303 18181979 9363547 30857731 58642669 111546435 645328247 5605027 38706809 14457349 25456133 44227723 33984931\n') == '376284721\n'
    assert solve('1\n536870912\n') == '1\n'
    assert solve('2\n536870912 387420489\n') == '570\n'
    print('OK')

if __name__ == '__main__':
    main()
