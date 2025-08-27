import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 2\n-1\n?\n') == 'Yes\n'
    assert solve('2 100\n-10000\n0\n1\n') == 'Yes'
    assert solve('4 5\n?\n1\n?\n1\n?\n') == 'No'
    assert solve('68 -9959\n-3666\n-3501\n9169\n5724\n1478\n-643\n-3039\n-5537\n-4295\n-1856\n-6720\n6827\n-39\n-9509\n-7005\n1942\n-5173\n-4564\n2390\n4604\n-6098\n-9847\n-9708\n2382\n7421\n8716\n9718\n9895\n-4553\n-8275\n4771\n1538\n-8131\n9912\n-4334\n-3702\n7035\n-106\n-1298\n-6190\n1321\n332\n7673\n-5336\n5141\n-2289\n-1748\n-3132\n-4454\n-2357\n2661\n2756\n-9964\n2859\n-1277\n-259\n-2472\n-9222\n2316\n-6965\n-7811\n-8158\n-9712\n105\n-960\n-1058\n9264\n-7353\n-2555\n') == 'No'
    assert solve('5 10\n5400\n-900\n-1014\n325\n-32\n1\n') == 'Yes'
    assert solve('5 -6\n-5400\n-2700\n414\n151\n-26\n1\n') == 'No'
    assert solve('10 100\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n?\n') == 'No'
    assert solve('9 100\n0\n0\n0\n0\n0\n0\n0\n0\n0\n?\n') == 'Yes\n'
    assert solve('4 0\n0\n-10000\n10000\n-10000\n10000\n') == 'Yes\n'
    assert solve('5 3\n?\n?\n?\n?\n?\n?\n') == 'Yes\n'
    assert solve('4 4\n?\n?\n?\n?\n?\n') == 'No'
    assert solve('5 6\n-5400\n-2700\n414\n151\n-26\n1\n') == 'Yes'
    assert solve('5 10\n30\n27\n-53\n5\n-10\n1\n') == 'Yes'
    assert solve('64 4\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n1\n') == 'No'
    assert solve('3 0\n5\n3\n?\n13\n') == 'No\n'
    assert solve('4 0\n?\n10000\n-10000\n15\n?\n') == 'Yes\n'
    assert solve('4 0\n0\n3\n?\n13\n?\n') == 'Yes\n'
    assert solve('5 0\n?\n-123\n534\n?\n?\n?\n') == 'No\n'
    assert solve('1 10000\n?\n?\n') == 'Yes\n'
    assert solve('1 10000\n0\n0\n') == 'Yes'
    print('OK')

if __name__ == '__main__':
    main()
