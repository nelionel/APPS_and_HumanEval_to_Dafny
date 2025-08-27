import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n-1 0\n0 -1\n1 0\n1 1\n') == '3 4\n'
    assert solve('6\n-1 0\n0 -1\n1 0\n1 1\n-4 -5\n-4 -6\n') == '5 6\n'
    assert solve('10\n8 6\n-7 -3\n9 8\n7 10\n-3 -8\n3 7\n6 -8\n-9 8\n9 2\n6 7\n') == '1 3\n'
    assert solve('20\n-9 8\n-7 3\n0 10\n3 7\n6 -9\n6 8\n7 -6\n-6 10\n-10 3\n-8 -10\n10 -2\n1 -8\n-8 10\n10 10\n10 6\n-5 6\n5 -8\n5 -9\n-9 -1\n9 2\n') == '13 16\n'
    assert solve('2\n351 -4175\n-328 -657\n') == '2 1\n'
    assert solve('3\n620 -1189\n8101 -2770\n3347 3473\n') == '1 2\n'
    assert solve('4\n-7061 -5800\n-3471 -9470\n-7639 2529\n5657 -6522\n') == '1 2\n'
    assert solve('5\n-7519 -3395\n-32 -257\n-4827 -1889\n9545 -7037\n2767 583\n') == '3 1\n'
    assert solve('6\n-5120 -3251\n8269 -7984\n841 3396\n3136 -7551\n-1280 -3013\n-3263 -3278\n') == '1 6\n'
    assert solve('7\n-2722 6597\n-3303 200\n6508 -1021\n-1107 -1042\n6875 7616\n-3047 6749\n662 -1979\n') == '1 6\n'
    assert solve('8\n-36 749\n5126 943\n1165 533\n-1647 -5725\n5031 6532\n5956 8447\n2297 -2284\n1986 6937\n') == '5 6\n'
    assert solve('9\n-391 -1706\n995 -5756\n-5013 -154\n1121 3160\n-7111 8303\n-7303 -2414\n-7791 -935\n7576 -9361\n1072 203\n') == '3 7\n'
    assert solve('10\n-9920 -5477\n9691 -3200\n754 885\n-1895 1768\n-941 1588\n6293 -2631\n-2288 9129\n4067 696\n-6754 9869\n-5747 701\n') == '5 9\n'
    assert solve('2\n1 0\n-1 0\n') == '1 2\n'
    assert solve('2\n0 1\n0 -1\n') == '1 2\n'
    assert solve('2\n2131 -3249\n-2131 3249\n') == '2 1\n'
    assert solve('3\n-5 1\n-5 -1\n5 0\n') == '1 2\n'
    assert solve('3\n-100 1\n-100 -1\n0 100\n') == '1 2\n'
    assert solve('3\n1 10\n10 1\n10 -1\n') == '3 2\n'
    assert solve('3\n3 0\n0 3\n1 -3\n') == '3 1\n'
    print('OK')

if __name__ == '__main__':
    main()
