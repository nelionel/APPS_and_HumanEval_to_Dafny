import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 4 6\n') == '1'
    assert solve('4\n2 3 6 6\n') == '2'
    assert solve('3\n6 15 10\n') == '3'
    assert solve('4\n2 3 5 7\n') == '-1'
    assert solve('6\n10 8 75 6 7 35\n') == '3'
    assert solve('1\n1\n') == '1'
    assert solve('2\n1 1\n') == '1'
    assert solve('2\n8 32\n') == '2'
    assert solve('1\n97969\n') == '1'
    assert solve('2\n313 313\n') == '2'
    assert solve('2\n97969 97969\n') == '1'
    assert solve('8\n6 15 35 77 143 221 34 26\n') == '3'
    assert solve('1\n998\n') == '-1'
    assert solve('3\n2 2 2\n') == '2'
    print('OK')

if __name__ == '__main__':
    main()
