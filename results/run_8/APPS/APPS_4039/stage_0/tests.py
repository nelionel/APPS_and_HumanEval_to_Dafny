import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 4\n4 6\n10 -2\n8 -1\n') == 'YES\n'
    assert solve('3 5\n4 -5\n4 -2\n1 3\n') == 'YES\n'
    assert solve('4 4\n5 2\n5 -3\n2 1\n4 -2\n') == 'YES\n'
    assert solve('3 10\n10 0\n10 -10\n30 0\n') == 'NO\n'
    assert solve('52 276\n303 6\n222 -6\n28 0\n93 6\n96 7\n223 0\n154 -4\n309 -7\n329 6\n94 3\n11 -3\n126 0\n210 2\n101 7\n154 4\n54 6\n33 5\n324 -4\n86 5\n220 -2\n137 -1\n49 -4\n109 6\n107 4\n270 2\n209 -2\n235 -5\n39 1\n110 5\n116 4\n155 1\n37 -1\n193 0\n356 -1\n320 -6\n261 -7\n316 6\n137 2\n165 2\n350 7\n224 6\n89 3\n149 7\n348 3\n271 3\n52 -5\n186 -5\n13 0\n173 -6\n285 2\n20 -5\n152 -5\n') == 'YES\n'
    assert solve('1 1\n1 0\n') == 'YES\n'
    assert solve('2 2\n1 2\n2 -2\n') == 'YES\n'
    assert solve('3 1\n1 0\n1 -1\n3 0\n') == 'NO\n'
    assert solve('4 1\n3 -1\n1 4\n2 -4\n4 2\n') == 'YES\n'
    assert solve('5 1\n4 5\n2 3\n4 5\n2 1\n5 3\n') == 'NO\n'
    assert solve('6 1\n4 6\n5 -6\n4 -3\n5 2\n2 4\n3 -5\n') == 'NO\n'
    assert solve('7 6\n2 3\n5 3\n7 2\n7 -1\n4 -4\n3 -4\n6 -6\n') == 'NO\n'
    assert solve('8 1\n2 8\n2 -6\n6 -5\n7 5\n6 8\n6 8\n2 5\n1 -2\n') == 'NO\n'
    assert solve('9 9\n9 -6\n1 -9\n5 -8\n7 -3\n4 1\n9 1\n1 -1\n1 -8\n7 8\n') == 'NO\n'
    assert solve('10 1\n7 -10\n2 -2\n7 5\n1 8\n10 -10\n5 6\n7 -9\n1 6\n6 4\n3 -2\n') == 'NO\n'
    assert solve('11 1\n6 -8\n4 11\n5 -10\n5 2\n8 7\n9 -1\n7 -10\n3 -10\n2 6\n3 4\n7 8\n') == 'NO\n'
    assert solve('12 10\n11 -12\n11 -5\n7 6\n2 1\n12 -2\n3 -12\n4 -12\n3 -11\n9 0\n9 4\n2 12\n5 -5\n') == 'NO\n'
    assert solve('13 11\n11 -7\n9 -11\n12 8\n12 4\n11 -12\n6 -4\n11 5\n5 -13\n5 -8\n10 2\n11 -8\n13 -11\n7 -10\n') == 'NO\n'
    assert solve('14 7\n4 -12\n5 -5\n4 -10\n14 3\n1 6\n4 -12\n6 -10\n4 -8\n5 -2\n2 -10\n9 -6\n1 6\n7 -4\n11 9\n') == 'NO\n'
    assert solve('15 11\n5 1\n1 -7\n14 6\n5 -7\n9 -3\n12 10\n9 -8\n8 -11\n8 12\n3 -1\n2 -1\n13 3\n13 -12\n3 12\n3 -5\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
