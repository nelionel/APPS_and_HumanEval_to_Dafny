import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 2 3\n') == '2\n'
    assert solve('3\n2 1 2\n') == '500000005\n'
    assert solve('6\n8 6 5 10 9 14\n') == '959563502\n'
    assert solve('6\n4 6 1 9 6 10\n') == '164351856\n'
    assert solve('6\n6 8 10 5 7 4\n') == '753705365\n'
    assert solve('5\n4 5 7 10 9\n') == '966269851\n'
    assert solve('6\n7 4 4 2 6 1\n') == '420386910\n'
    assert solve('5\n9 7 4 4 1\n') == '825396833\n'
    assert solve('6\n9 7 3 6 10 10\n') == '112195771\n'
    assert solve('6\n5 10 7 2 3 5\n') == '845619056\n'
    assert solve('6\n6 3 4 5 5 5\n') == '880111120\n'
    assert solve('6\n4 5 10 1 2 2\n') == '675000007\n'
    assert solve('6\n2 10 3 7 3 2\n') == '260714290\n'
    assert solve('1\n78261382\n') == '1\n'
    assert solve('6\n1 1 1 1 1 1\n') == '1\n'
    assert solve('2\n936650041 936650041\n') == '810041539\n'
    assert solve('2\n314715976 314715976\n') == '588980158\n'
    assert solve('2\n497417225 497417225\n') == '168365873\n'
    assert solve('6\n52157073 52157073 52157073 52157073 52157073 52157073\n') == '304539131\n'
    assert solve('6\n680824625 680824626 680824626 680824624 680824626 680824624\n') == '655804632\n'
    print('OK')

if __name__ == '__main__':
    main()
