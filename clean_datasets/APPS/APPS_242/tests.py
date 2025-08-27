import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == '5\n5 6 7 8 9 '
    assert solve('5\n') == '0'
    assert solve('2\n') == '5\n10 11 12 13 14 '
    assert solve('3\n') == '5\n15 16 17 18 19 '
    assert solve('7\n') == '5\n30 31 32 33 34 '
    assert solve('12\n') == '5\n50 51 52 53 54 '
    assert solve('15\n') == '5\n65 66 67 68 69 '
    assert solve('18\n') == '5\n75 76 77 78 79 '
    assert solve('38\n') == '5\n155 156 157 158 159 '
    assert solve('47\n') == '5\n195 196 197 198 199 '
    assert solve('58\n') == '5\n240 241 242 243 244 '
    assert solve('66\n') == '5\n270 271 272 273 274 '
    assert solve('70\n') == '5\n285 286 287 288 289 '
    assert solve('89\n') == '5\n365 366 367 368 369 '
    assert solve('417\n') == '5\n1675 1676 1677 1678 1679 '
    assert solve('815\n') == '5\n3265 3266 3267 3268 3269 '
    assert solve('394\n') == '5\n1585 1586 1587 1588 1589 '
    assert solve('798\n') == '0'
    assert solve('507\n') == '5\n2035 2036 2037 2038 2039 '
    assert solve('406\n') == '5\n1630 1631 1632 1633 1634 '
    print('OK')

if __name__ == '__main__':
    main()
