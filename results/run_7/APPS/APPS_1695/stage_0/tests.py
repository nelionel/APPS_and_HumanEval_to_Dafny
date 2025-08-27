import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 4\nABCD\nABCE\n1 2 3 4\n') == '16'
    assert solve('3 3\nABC\nBCD\nCDE\n5 4 12\n') == '21'
    assert solve('2 5\nABCDE\nABCDE\n2 3 5 7 11\n') == '56'
    assert solve('6 5\nAAAAA\nAAAAB\nAAABB\nAABBB\nABBBB\nBBBBB\n999 13 877 342 1\n') == '9051'
    assert solve('1 1\nD\n965\n') == '965'
    assert solve('2 1\nB\nA\n317\n') == '317'
    assert solve('1 2\nBC\n741 648\n') == '1389'
    assert solve('2 2\nEB\nEB\n541 569\n') == '2220'
    assert solve('10 10\nCBBBBBBBBB\nABBBBEBBBB\nBDBBBBBBBB\nBBBBBBBBBB\nBABBBBBEBB\nEBBBBBBBBB\nBBBCBDCBBB\nBEBBEBBBBB\nBBBBBBBBBB\nBBBDBBBABB\n840 678 490 900 683 84 256 233 468 856\n') == '46953'
    assert solve('3 2\nDC\nBA\nDD\n183 761\n') == '1127'
    assert solve('2 3\nDAD\nADB\n842 632 630\n') == '2104'
    assert solve('3 3\nAAB\nBBA\nABA\n958 928 451\n') == '4674'
    assert solve('5 5\nDDDDD\nDDDDD\nDDDDD\nDDDDD\nDDDDD\n269 404 573 794 923\n') == '14815'
    print('OK')

if __name__ == '__main__':
    main()
