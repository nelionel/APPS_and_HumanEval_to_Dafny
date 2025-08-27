import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 -1 2\n') == '1\n'
    assert solve('2\n-1 -1\n') == '200\n'
    assert solve('3\n-1 -1 -1\n') == '40000\n'
    assert solve('5\n1 -1 -1 4 4\n') == '206\n'
    assert solve('5\n1 3 4 1 1\n') == '0\n'
    assert solve('7\n1 -1 -1 -1 -1 7 6\n') == '5117500\n'
    assert solve('5\n1 -1 -1 4 2\n') == '200\n'
    assert solve('8\n-1 -1 -1 59 -1 -1 -1 -1\n') == '658449230\n'
    assert solve('2\n38 38\n') == '1\n'
    assert solve('8\n12 35 58 58 39 41 41 20\n') == '1\n'
    assert solve('10\n-1 -1 -1 -1 -1 -1 -1 -1 -1 -1\n') == '420017274\n'
    assert solve('4\n200 -1 -1 200\n') == '1\n'
    assert solve('3\n-1 200 -1\n') == '399\n'
    assert solve('2\n-1 35\n') == '1\n'
    assert solve('2\n29 49\n') == '0\n'
    assert solve('2\n24 -1\n') == '1\n'
    assert solve('37\n52 52 66 149 149 130 47 47 26 110 185 -1 73 73 65 -1 -1 130 -1 -1 -1 94 97 190 -1 -1 49 49 54 -1 92 92 5 25 48 79 79\n') == '903952722\n'
    assert solve('15\n-1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 20\n') == '368187329\n'
    print('OK')

if __name__ == '__main__':
    main()
