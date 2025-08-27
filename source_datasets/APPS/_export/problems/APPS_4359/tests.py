import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('29\n20\n7\n35\n120\n') == '215\n'
    assert solve('101\n86\n119\n108\n57\n') == '481\n'
    assert solve('123\n123\n123\n123\n123\n') == '643\n'
    assert solve('39\n59\n79\n29\n69\n') == '279\n'
    assert solve('10\n80\n110\n70\n90\n') == '360\n'
    assert solve('64\n94\n13\n24\n84\n') == '303\n'
    assert solve('57\n87\n123\n67\n47\n') == '393\n'
    assert solve('72\n106\n4\n101\n85\n') == '391\n'
    assert solve('1\n1\n1\n1\n1\n') == '41\n'
    assert solve('13\n20\n17\n4\n5\n') == '73\n'
    print('OK')

if __name__ == '__main__':
    main()
