import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 2\n1 1\n3 4\n') == '4\n'
    assert solve('5 2\n3 3\n5 5\n') == '0\n'
    assert solve('5 1\n1 2\n') == '5\n'
    assert solve('60 3\n5 8\n1 3\n10 15\n') == '221823067\n'
    assert solve('4 1\n2 2\n') == '0\n'
    assert solve('6 2\n4 4\n5 5\n') == '1\n'
    assert solve('5 2\n2 2\n5 5\n') == '1\n'
    assert solve('6 5\n1 1\n2 2\n6 6\n5 5\n4 4\n') == '11\n'
    assert solve('7 3\n5 5\n6 6\n2 2\n') == '2\n'
    assert solve('7 5\n2 2\n7 7\n5 5\n3 3\n6 6\n') == '3\n'
    assert solve('3 1\n3 3\n') == '0\n'
    assert solve('2 2\n2 2\n1 1\n') == '1\n'
    assert solve('5 1\n2 2\n') == '1\n'
    assert solve('10 10\n1 1\n9 9\n10 10\n5 5\n4 4\n8 8\n7 7\n3 3\n2 2\n6 6\n') == '256\n'
    assert solve('2 1\n2 2\n') == '0\n'
    assert solve('200000 10\n195313 197047\n198503 199144\n199910 200000\n193793 195312\n186922 193792\n199860 199909\n199145 199570\n197048 198502\n1 186921\n199571 199859\n') == '946746535\n'
    assert solve('199991 1\n55981 55990\n') == '0\n'
    assert solve('199993 10\n23896 23905\n92651 92660\n184931 184940\n101332 101341\n126813 126822\n52635 52644\n9715 9724\n58620 58629\n158573 158582\n190934 190943\n') == '0\n'
    assert solve('199994 9\n120665 120674\n126509 126518\n159840 159849\n155914 155923\n18928 18937\n90888 90897\n144478 144487\n122278 122287\n176875 176884\n') == '0\n'
    assert solve('199991 4\n38095 58998\n93036 121909\n1 38084\n59009 93025\n') == '561696664\n'
    print('OK')

if __name__ == '__main__':
    main()
