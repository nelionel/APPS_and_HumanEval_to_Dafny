import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 6\n2 3\n') == '1\n1 6\n2 3\n'
    assert solve('36 5\n10 16\n') == '3\n16 5\n5 16\n'
    assert solve('3 5\n2 1\n') == '-1\n'
    assert solve('36 5\n10 12\n') == '1\n24 5\n10 12\n'
    assert solve('1 1\n1 1\n') == '0\n1 1\n1 1\n'
    assert solve('2 1\n1 2\n') == '0\n2 1\n1 2\n'
    assert solve('3 6\n2 1\n') == '4\n1 2\n2 1\n'
    assert solve('1 27\n1 1\n') == '6\n1 1\n1 1\n'
    assert solve('2 5\n20 2\n') == '2\n2 5\n5 2\n'
    assert solve('40 5\n150 36\n') == '6\n40 5\n25 8\n'
    assert solve('60 1080\n60 45\n') == '5\n5 540\n60 45\n'
    assert solve('2160 3240\n7200 384\n') == '5\n640 2160\n3600 384\n'
    assert solve('51840 900\n48 27000\n') == '6\n1440 900\n48 27000\n'
    assert solve('100 200\n7200 25\n') == '4\n100 200\n800 25\n'
    assert solve('112500 96\n375 2400\n') == '4\n9375 96\n375 2400\n'
    assert solve('432000 3000\n4800 10000\n') == '6\n16000 3000\n4800 10000\n'
    assert solve('7 1\n1 7\n') == '0\n7 1\n1 7\n'
    assert solve('12 39\n13 3\n') == '4\n1 39\n13 3\n'
    assert solve('906992640 544195584\n906992640 725594112\n') == '2\n604661760 544195584\n453496320 725594112\n'
    assert solve('859963392 644972544\n725594112 967458816\n') == '6\n214990848 644972544\n143327232 967458816\n'
    print('OK')

if __name__ == '__main__':
    main()
