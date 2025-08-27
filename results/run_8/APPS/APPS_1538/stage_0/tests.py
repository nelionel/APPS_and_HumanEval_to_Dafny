import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 2 3\n') == '1\n'
    assert solve('4\n4 2 4 3\n') == '2\n'
    assert solve('10\n58 58 58 58 58 58 58 58 58 58\n') == '10\n'
    assert solve('10\n86 89 89 86 86 89 86 86 89 89\n') == '5\n'
    assert solve('100\n981 288 186 186 292 876 341 288 981 360 783 907 292 186 341 292 360 876 360 360 981 398 783 288 292 398 876 981 398 907 783 360 288 981 907 186 360 288 186 981 186 288 907 876 288 907 876 360 341 292 907 783 907 783 292 981 907 292 876 398 783 876 398 341 876 186 288 186 981 341 398 360 907 981 341 186 292 981 292 398 876 783 292 186 360 292 288 292 876 398 288 292 341 288 398 360 360 292 981 360\n') == '14\n'
    assert solve('1\n1\n') == '1\n'
    assert solve('1\n9\n') == '1\n'
    assert solve('1\n5\n') == '1\n'
    assert solve('1\n2\n') == '1\n'
    assert solve('1\n131\n') == '1\n'
    assert solve('9\n1 1 1 1 1 1 1 1 1\n') == '9\n'
    assert solve('11\n1 1 1 1 1 1 1 1 1 1 1\n') == '11\n'
    assert solve('8\n1 2 3 4 5 6 7 8\n') == '1\n'
    assert solve('8\n1 1 1 1 1 1 1 1\n') == '8\n'
    assert solve('5\n1 1 1 1 1\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
