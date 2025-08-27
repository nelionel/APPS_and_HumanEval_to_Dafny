import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 1 1\n') == '1'
    assert solve('8\n8 7 6 5 4 3 2 1\n') == '8'
    assert solve('24\n1 8 1 2 8 2 3 8 3 4 8 4 5 8 5 6 8 6 7 8 7 8 8 8\n') == '17'
    assert solve('1\n8\n') == '1'
    assert solve('2\n5 4\n') == '2'
    assert solve('3\n3 3 2\n') == '2'
    assert solve('18\n3 6 6 8 8 1 1 4 4 3 3 5 5 7 7 2 2 3\n') == '16'
    assert solve('5\n2 6 1 2 6\n') == '3'
    assert solve('6\n4 3 1 6 7 4\n') == '5'
    assert solve('7\n8 8 2 6 1 8 5\n') == '5'
    assert solve('8\n2 8 4 7 5 3 6 1\n') == '8'
    assert solve('8\n8 6 3 6 7 5 5 3\n') == '5'
    assert solve('15\n5 2 2 7 5 2 6 4 3 8 1 8 4 2 7\n') == '9'
    assert solve('15\n8 8 1 6 2 2 4 5 4 2 4 8 2 5 2\n') == '6'
    assert solve('16\n8 2 1 5 7 6 2 5 4 4 8 2 2 6 3 8\n') == '10'
    assert solve('16\n2 2 8 8 5 5 3 3 7 7 1 1 6 6 4 4\n') == '16'
    assert solve('18\n4 3 3 3 7 7 5 2 1 1 3 3 6 1 2 4 1 8\n') == '11'
    assert solve('30\n5 5 4 8 6 6 7 7 8 2 2 2 1 4 4 4 8 8 6 3 5 7 7 3 7 1 6 1 1 8\n') == '19'
    assert solve('30\n1 7 2 2 2 3 1 1 1 3 7 3 7 3 7 7 1 7 6 6 6 5 5 5 4 4 4 8 8 8\n') == '24'
    assert solve('120\n6 7 8 5 2 8 5 4 6 4 3 2 5 6 5 7 5 7 1 7 4 6 4 1 4 1 1 7 6 7 3 7 4 7 4 6 4 7 6 6 6 5 5 7 3 5 3 7 2 2 4 2 5 6 8 4 1 2 2 8 3 3 2 5 6 4 3 6 2 4 1 4 2 8 8 3 7 6 4 7 2 7 3 3 8 8 6 8 7 7 6 8 3 2 5 2 6 5 7 5 7 5 3 2 6 2 6 5 7 8 7 7 2 6 5 4 2 3 1 8\n') == '34'
    print('OK')

if __name__ == '__main__':
    main()
