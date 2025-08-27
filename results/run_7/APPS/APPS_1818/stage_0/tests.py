import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 2 4\n') == '3\n'
    assert solve('3\n5 3 1\n') == '1\n'
    assert solve('2\n469264357 996569493\n') == '0\n'
    assert solve('6\n396640239 62005863 473635171 329666981 510631133 207643327\n') == '2\n'
    assert solve('8\n851991424 32517099 310793856 776130403 342626527 58796623 49544509 517126753\n') == '2\n'
    assert solve('7\n481003311 553247971 728349004 258700257 916143165 398096105 412826266\n') == '2\n'
    assert solve('4\n363034183 741262741 657823174 453546052\n') == '1\n'
    assert solve('8\n7 1 2 7 6 8 6 5\n') == '7\n'
    assert solve('2\n1 1\n') == '1\n'
    assert solve('2\n7 1\n') == '0\n'
    assert solve('1\n1\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
