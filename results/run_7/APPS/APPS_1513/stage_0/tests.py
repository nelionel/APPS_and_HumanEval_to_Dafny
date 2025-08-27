import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 100 2\n20 30 75 80\n') == '17\n'
    assert solve('5 100 3\n1 2 4 60 87\n') == '6\n'
    assert solve('1 1000000000 1\n228\n') == '1\n'
    assert solve('1 1 1\n1\n') == '1\n'
    assert solve('2 1000000000 1\n1 1000000000\n') == '1000000000\n'
    assert solve('2 1000000000 2\n1 1000000000\n') == '2\n'
    assert solve('4 10 4\n1 3 6 10\n') == '4\n'
    assert solve('3 8 1\n2 6 7\n') == '6\n'
    assert solve('3 8 2\n4 6 8\n') == '4\n'
    assert solve('3 8 3\n1 2 6\n') == '3\n'
    assert solve('4 8 1\n3 4 6 8\n') == '6\n'
    assert solve('4 8 2\n2 3 6 8\n') == '5\n'
    assert solve('4 8 3\n3 4 7 8\n') == '4\n'
    assert solve('5 8 1\n2 4 5 6 7\n') == '6\n'
    assert solve('5 8 2\n1 2 4 7 8\n') == '6\n'
    assert solve('5 8 3\n3 5 6 7 8\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
