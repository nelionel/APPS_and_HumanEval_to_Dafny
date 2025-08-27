import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10 3 2\n') == '3/10\n'
    assert solve('7 1 2\n') == '3/7\n'
    assert solve('1 1 1\n') == '1/1\n'
    assert solve('5814 31 7\n') == '94/2907\n'
    assert solve('94268 813 766\n') == '765/94268\n'
    assert solve('262610 5583 4717\n') == '2358/131305\n'
    assert solve('3898439 96326 71937\n') == '71936/3898439\n'
    assert solve('257593781689876390 32561717 4411677\n') == '7914548537/257593781689876390\n'
    assert solve('111319886766128339 7862842484895022 3003994959686829\n') == '3003994959686828/111319886766128339\n'
    assert solve('413850294331656955 570110918058849723 409853735661743839\n') == '409853735661743838/413850294331656955\n'
    assert solve('3000000000000000000 2999999999999999873 2999999999999999977\n') == '23437499999999999/23437500000000000\n'
    assert solve('9 6 1\n') == '1/9\n'
    assert solve('32 9 2\n') == '3/32\n'
    assert solve('976 5 6\n') == '41/244\n'
    assert solve('5814 31 7\n') == '94/2907\n'
    assert solve('94268 714 345\n') == '689/94268\n'
    assert solve('262610 5583 4717\n') == '2358/131305\n'
    assert solve('3898439 96326 71937\n') == '71936/3898439\n'
    assert solve('54682301 778668 253103\n') == '253102/54682301\n'
    assert solve('329245015 1173508 8918834\n') == '1173507/329245015\n'
    print('OK')

if __name__ == '__main__':
    main()
