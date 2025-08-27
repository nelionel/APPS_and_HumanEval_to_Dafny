import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 2 4\n3 4\n1 1\n') == '8\n'
    assert solve('5 4 0\n1 2\n3 1\n') == '7\n'
    assert solve('5 4 0\n5 14\n1 -1\n') == '55\n'
    assert solve('10 7 2\n7 9\n9 -1\n') == '45\n'
    assert solve('20 5 19\n163 174\n4 1\n') == '2436\n'
    assert solve('1000 610 733\n226 690\n357 1\n') == '84870\n'
    assert solve('40 31 14\n628 1000\n36 1\n') == '17000\n'
    assert solve('100 20 83\n186 434\n64 -1\n') == '27342\n'
    assert solve('200 179 81\n126 457\n37 -1\n') == '44786\n'
    assert solve('400 30 81\n193 1000\n338 1\n') == '51000\n'
    assert solve('500 397 440\n202 1000\n75 1\n') == '43000\n'
    assert solve('600 443 587\n260 1000\n548 -1\n') == '144000\n'
    assert solve('799 254 294\n539 1000\n284 -1\n') == '40000\n'
    assert solve('801 489 351\n86 702\n125 1\n') == '96836\n'
    assert solve('999 951 297\n62 106\n574 1\n') == '69324\n'
    assert solve('1000 711 437\n42 126\n745 1\n') == '34356\n'
    assert solve('1000 812 761\n230 1000\n696 -1\n') == '51000\n'
    assert solve('1000 913 474\n34 162\n566 -1\n') == '71118\n'
    assert solve('1000 394 798\n155 673\n954 -1\n') == '271560\n'
    assert solve('1000 876 884\n299 1000\n825 1\n') == '8000\n'
    print('OK')

if __name__ == '__main__':
    main()
