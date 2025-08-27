import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 1 1 1 1\n') == '1\n'
    assert solve('3\n2 0 -1\n') == '2\n'
    assert solve('4\n5 -6 -5 1\n') == '4\n'
    assert solve('1\n0\n') == '0\n'
    assert solve('2\n21794 -79194\n') == '2\n'
    assert solve('3\n-63526 95085 -5239\n') == '3\n'
    assert solve('3\n0 53372 -20572\n') == '2\n'
    assert solve('13\n-2075 -32242 27034 -37618 -96962 82203 64846 48249 -71761 28908 -21222 -61370 46899\n') == '13\n'
    assert solve('5\n806 0 1308 1954 683\n') == '4\n'
    assert solve('8\n-26 0 -249 -289 -126 -206 288 -11\n') == '7\n'
    assert solve('10\n2 2 2 1 2 -1 0 2 -1 1\n') == '3\n'
    assert solve('1\n8\n') == '1\n'
    assert solve('3\n0 0 0\n') == '0\n'
    assert solve('10\n1 2 3 4 5 6 7 8 9 10\n') == '10\n'
    assert solve('5\n2 0 -1 0 0\n') == '2\n'
    assert solve('2\n0 0\n') == '0\n'
    assert solve('5\n0 0 0 0 0\n') == '0\n'
    assert solve('2\n1 0\n') == '1\n'
    assert solve('2\n-1 0\n') == '1\n'
    assert solve('4\n0 0 0 0\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
