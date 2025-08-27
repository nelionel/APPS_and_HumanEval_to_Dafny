import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n10 1\n20 2\n30 3\n') == '180\n'
    assert solve('3\n3 1\n2 2\n4 3\n') == '21\n'
    assert solve('1\n5 10\n') == '50\n'
    assert solve('10\n168 538\n836 439\n190 873\n206 47\n891 591\n939 481\n399 898\n859 466\n701 777\n629 222\n') == '3478056\n'
    assert solve('42\n13 62\n114 242\n265 839\n756 349\n298 476\n533 704\n348 277\n554 573\n654 112\n429 836\n574 766\n909 415\n163 891\n532 983\n873 457\n719 117\n1 302\n170 634\n166 585\n721 231\n208 609\n128 246\n845 726\n604 119\n859 110\n568 515\n656 913\n113 166\n794 566\n834 860\n983 596\n545 819\n167 9\n960 73\n260 607\n173 378\n417 938\n362 819\n800 939\n246 834\n746 440\n42 643\n') == '13474964\n'
    assert solve('3\n379 820\n923 407\n916 853\n') == '1512797\n'
    assert solve('3\n99 768\n477 885\n169 118\n') == '614190\n'
    assert solve('3\n227 612\n223 259\n423 895\n') == '731790\n'
    assert solve('3\n651 161\n480 32\n485 672\n') == '455616\n'
    assert solve('3\n779 301\n34 214\n442 937\n') == '728049\n'
    assert solve('3\n203 145\n780 692\n992 713\n') == '1366821\n'
    assert solve('3\n627 286\n37 65\n53 490\n') == '235752\n'
    assert solve('3\n755 938\n487 543\n307 459\n') == '1307660\n'
    assert solve('3\n475 487\n41 20\n368 236\n') == '352925\n'
    assert solve('3\n922 71\n719 26\n462 700\n') == '515398\n'
    assert solve('2\n881 4\n788 2\n') == '5286\n'
    assert solve('2\n1 304\n8 892\n') == '8028\n'
    assert solve('3\n227 2\n223 9\n423 5\n') == '6768\n'
    assert solve('3\n7 612\n3 259\n3 895\n') == '11635\n'
    assert solve('4\n573 7\n169 9\n447 7\n947 3\n') == '19224\n'
    print('OK')

if __name__ == '__main__':
    main()
