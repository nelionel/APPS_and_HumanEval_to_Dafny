import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n2 2 3\n1 1\n') == '1\n'
    assert solve('3\n1 2 3\n1 1\n') == '0\n'
    assert solve('8\n7 2 2 5 4 3 1 1\n1 1 1 4 4 5 6\n') == '4\n'
    assert solve('6\n7 7 7 7 7 7\n1 1 1 1 1\n') == '0\n'
    assert solve('6\n3 1 1 1 2 2\n1 1 1 1 1\n') == '2\n'
    assert solve('6\n1 2 3 4 5 6\n1 2 3 4 5\n') == '6\n'
    assert solve('7\n15 3 5 1 2 4 8\n1 1 2 2 3 3\n') == '11\n'
    assert solve('7\n15 3 5 1 2 4 9\n1 1 2 2 3 3\n') == '2\n'
    assert solve('7\n15 16 32 1 2 4 9\n1 1 2 2 3 3\n') == '0\n'
    assert solve('6\n49 70 74 18 64 63\n1 2 2 1 5\n') == '0\n'
    assert solve('9\n15 17 68 100 31 32 79 48 100\n1 2 3 4 3 6 6 2\n') == '0\n'
    assert solve('5\n87 100 12 93 86\n1 1 3 4\n') == '0\n'
    assert solve('3\n7751 9661 9437\n1 1\n') == '0\n'
    assert solve('8\n5201 769 1896 5497 1825 9718 7784 5952\n1 2 3 4 2 1 7\n') == '0\n'
    assert solve('2\n1848 2048\n1\n') == '0\n'
    assert solve('7\n588300 370437 481646 898447 78363 612652 998152\n1 2 3 2 5 1\n') == '0\n'
    assert solve('5\n753534 24400 461709 881954 452720\n1 2 3 1\n') == '0\n'
    assert solve('10\n191029 704946 159138 387479 61727 310778 534080 300097 442549 542174\n1 2 3 4 4 1 7 1 9\n') == '0\n'
    assert solve('4\n9849878 7525175 2569229 7972892\n1 2 2\n') == '0\n'
    assert solve('9\n734917 6649640 8476531 7374030 3139097 8258293 114238 8589112 7847119\n1 2 3 3 1 1 7 8\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
