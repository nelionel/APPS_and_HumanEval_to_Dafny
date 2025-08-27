import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 10 5\n200 6\n') == '39\n'
    assert solve('3 1 5\n7 2\n') == '15\n'
    assert solve('100 100 100\n1 1000000\n') == '124\n'
    assert solve('1000 1000 1000\n1 1000000000\n') == '1024\n'
    assert solve('125 577 124\n7716799 6501425\n') == '1268\n'
    assert solve('624 919 789\n436620192 451753897\n') == '509\n'
    assert solve('314 156 453\n9938757 14172410\n') == '1104\n'
    assert solve('301 497 118\n11874825 13582548\n') == '994\n'
    assert solve('491 980 907\n253658701 421137262\n') == '3985\n'
    assert solve('35 296 7\n70033 65728\n') == '499\n'
    assert solve('186 312 492\n19512588 5916903\n') == '1560\n'
    assert solve('149 186 417\n11126072 11157575\n') == '85\n'
    assert solve('147 917 539\n55641190 66272443\n') == '952\n'
    assert solve('200 970 827\n113595903 145423943\n') == '1484\n'
    assert solve('32 15 441\n163561 23326\n') == '202\n'
    assert solve('748 428 661\n136899492 11286206\n') == '5347\n'
    assert solve('169 329 585\n30712888 19040968\n') == '1430\n'
    assert solve('885 743 317\n191981621 16917729\n') == '2825\n'
    assert solve('245 168 720\n24072381 125846\n') == '726\n'
    assert solve('593 174 843\n72930566 9954376\n') == '2650\n'
    print('OK')

if __name__ == '__main__':
    main()
