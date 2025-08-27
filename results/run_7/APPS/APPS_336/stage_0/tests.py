import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 1 1 1 2\n') == '2\n'
    assert solve('3 3 1 2 3\n') == '6\n'
    assert solve('1 1 1 1 1\n') == '1\n'
    assert solve('1000 522 575 426 445\n') == '774000\n'
    assert solve('99000 52853 14347 64237 88869\n') == '1296306000\n'
    assert solve('100000 2 2 2 2\n') == '10000000000\n'
    assert solve('2 1 1 2 2\n') == '0\n'
    assert solve('10 9 10 8 10\n') == '70\n'
    assert solve('100 19 16 35 83\n') == '1700\n'
    assert solve('1000 102 583 606 929\n') == '150000\n'
    assert solve('10000 1816 3333 6908 7766\n') == '4750000\n'
    assert solve('100000 80015 84290 50777 30497\n') == '1696900000\n'
    assert solve('100000 64022 49026 55956 88430\n') == '6866200000\n'
    assert solve('100000 10263 46628 10268 22948\n') == '5095500000\n'
    assert solve('100000 81311 81584 51625 57276\n') == '4600600000\n'
    assert solve('100000 77594 3226 21255 8541\n') == '1291800000\n'
    assert solve('100000 65131 35523 58220 87645\n') == '5478900000\n'
    assert solve('100000 83958 32567 91083 95317\n') == '3012500000\n'
    assert solve('100000 36851 54432 21164 85520\n') == '1806300000\n'
    assert solve('100000 55732 17473 23832 75148\n') == '7422500000\n'
    print('OK')

if __name__ == '__main__':
    main()
