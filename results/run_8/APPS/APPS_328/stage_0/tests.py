import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 1\n1 2\n2 1\n') == '3'
    assert solve('4\n1 1\n1 2\n2 1\n2 2\n') == '4'
    assert solve('1\n233 666\n') == '899'
    assert solve('5\n7 7\n5 8\n8 5\n4 9\n9 4\n') == '14'
    assert solve('10\n100 34\n27 17\n17 73\n12 60\n53 25\n46 31\n61 86\n22 91\n82 91\n8 41\n') == '173'
    assert solve('2\n5 5\n7 2\n') == '10'
    assert solve('2\n5 5\n2 7\n') == '10'
    assert solve('2\n5 1\n3 4\n') == '7'
    assert solve('2\n2 3\n5 1\n') == '6'
    assert solve('2\n6 1\n4 4\n') == '8'
    assert solve('2\n30 30\n1 100\n') == '101'
    assert solve('2\n1 8\n5 5\n') == '10'
    assert solve('2\n1 10\n6 6\n') == '12'
    assert solve('2\n3 3\n1 6\n') == '7'
    assert solve('2\n1 9\n4 7\n') == '11'
    assert solve('2\n3 5\n1 6\n') == '8'
    assert solve('2\n6 7\n3 9\n') == '13'
    assert solve('2\n4 6\n1 8\n') == '10'
    assert solve('2\n1 7\n5 4\n') == '9'
    assert solve('3\n100 1\n1 100\n67 67\n') == '134'
    print('OK')

if __name__ == '__main__':
    main()
