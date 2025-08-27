import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 3\n4 3 4 1 6\nRROWW\n') == '11\n'
    assert solve('5 2\n10 20 14 20 11\nRRRRR\n') == '-1\n'
    assert solve('11 5\n5 6 3 2 3 4 7 5 4 5 6\nRWOORWORROW\n') == '28\n'
    assert solve('15 10\n8560 6244 9607 5137 7187 3217 5527 9919 282 8748 3529 6110 5767 521 3393\nOWRWOORWRORWWRO\n') == '64282\n'
    assert solve('10 4\n1208 5835 2637 5827 3722 6837 3499 6438 43 5333\nWRRWRWRWRW\n') == '-1\n'
    assert solve('13 3\n9675 8988 5499 6356 5083 6067 5580 4580 6735 3617 9536 8218 3265\nRRWRRROWRWWWW\n') == '24243\n'
    assert solve('13 7\n8543 3460 1282 3956 8203 762 6059 9361 4427 8868 5849 3439 8891\nWWOOOOWOWWRWO\n') == '54352\n'
    assert solve('30 15\n7926 577 5009 7237 4395 3239 8994 4429 8126 2925 139 320 4442 3397 1292 2800 9505 6043 5946 8058 4031 6871 4689 1977 73 440 5320 5290 4707 387\nOOWOWWORRWOWORWRRRRWORROOWWROW\n') == '91633\n'
    assert solve('1 1\n100\nO\n') == '-1\n'
    assert solve('1 1\n1059\nO\n') == '-1\n'
    assert solve('2 2\n9907 4483\nOO\n') == '-1\n'
    assert solve('1 1\n6750\nW\n') == '-1\n'
    assert solve('2 2\n144 174\nOW\n') == '318\n'
    assert solve('3 2\n776 4797 9449\nOWO\n') == '14246\n'
    assert solve('2 2\n3486 8968\nWW\n') == '-1\n'
    assert solve('3 2\n2330 2140 3440\nWOW\n') == '5580\n'
    assert solve('4 2\n1175 8186 4321 1810\nWWOO\n') == '12507\n'
    assert solve('1 1\n6479\nR\n') == '-1\n'
    assert solve('2 2\n8512 9903\nOR\n') == '18415\n'
    assert solve('3 2\n7035 5046 7357\nOOR\n') == '14392\n'
    print('OK')

if __name__ == '__main__':
    main()
