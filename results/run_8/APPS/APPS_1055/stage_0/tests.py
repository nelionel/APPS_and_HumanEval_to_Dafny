import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 2 2 4\n') == '4\n'
    assert solve('8\n11 12 1 2 13 14 3 4\n') == '2\n'
    assert solve('4\n7 6 5 4\n') == '1\n'
    assert solve('1\n100\n') == '1\n'
    assert solve('2\n34 56\n') == '2\n'
    assert solve('2\n67 10\n') == '1\n'
    assert solve('16\n1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16\n') == '16\n'
    assert solve('8\n73 97 9 72 82 69 8 86\n') == '2\n'
    assert solve('16\n78 16 40 90 4 13 99 19 41 47 50 68 71 79 96 76\n') == '4\n'
    assert solve('16\n2 7 13 15 15 40 51 54 73 84 85 92 94 68 68 96\n') == '8\n'
    assert solve('16\n2 10 11 12 37 43 45 48 48 64 77 82 91 38 66 76\n') == '8\n'
    assert solve('16\n71 23 16 21 29 34 39 69 74 76 80 84 85 97 36 49\n') == '4\n'
    assert solve('8\n29 35 65 76 94 99 52 76\n') == '4\n'
    assert solve('8\n65 66 54 34 47 75 83 87\n') == '4\n'
    assert solve('16\n48 3 96 82 6 43 54 11 15 27 49 49 51 63 73 98\n') == '8\n'
    assert solve('16\n63 42 13 15 39 42 42 44 46 56 58 62 67 82 84 93\n') == '8\n'
    assert solve('16\n2 10 10 25 33 39 49 63 67 79 79 80 86 94 38 54\n') == '8\n'
    assert solve('16\n12 17 18 51 52 54 56 59 68 74 88 91 98 100 66 49\n') == '8\n'
    assert solve('16\n6 21 27 30 40 51 69 75 77 92 66 74 39 23 61 63\n') == '8\n'
    assert solve('16\n8 8 21 29 35 36 39 47 59 59 67 70 83 90 100 63\n') == '8\n'
    print('OK')

if __name__ == '__main__':
    main()
