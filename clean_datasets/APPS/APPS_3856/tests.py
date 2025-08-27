import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n10 1\n20 2\n30 3\n') == '180\n'
    assert solve('3\n3 1\n2 2\n4 3\n') == '21\n'
    assert solve('1\n5 10\n') == '50\n'
    assert solve('1\n1 1\n') == '1\n'
    assert solve('1\n1000 1000\n') == '1000000\n'
    assert solve('1\n1 1000\n') == '1000\n'
    assert solve('2\n1 1000\n1000 1\n') == '2000\n'
    assert solve('2\n1 1\n1000 1000\n') == '1001000\n'
    assert solve('1\n1000 1\n') == '1000\n'
    assert solve('5\n407 830\n12 199\n768 215\n668 28\n628 310\n') == '1070700\n'
    assert solve('3\n379 820\n923 407\n916 853\n') == '1570946\n'
    assert solve('3\n99 768\n477 885\n169 118\n') == '614190\n'
    assert solve('3\n227 612\n223 259\n423 895\n') == '781335\n'
    assert solve('3\n651 161\n480 32\n485 672\n') == '756672\n'
    assert solve('3\n779 301\n34 214\n442 937\n') == '728049\n'
    assert solve('3\n203 145\n780 692\n992 713\n') == '1366821\n'
    assert solve('3\n627 286\n37 65\n53 490\n') == '235752\n'
    assert solve('3\n755 938\n487 543\n307 459\n') == '1307660\n'
    assert solve('3\n475 487\n41 20\n368 236\n') == '366224\n'
    assert solve('3\n922 71\n719 26\n462 700\n') == '1013790\n'
    print('OK')

if __name__ == '__main__':
    main()
