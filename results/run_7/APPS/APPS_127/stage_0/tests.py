import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 2\n2 1\n3 5\n2 3\n1 5\n') == '10'
    assert solve('4 1\n0 2\n0 3\n3 5\n0 6\n') == '5'
    assert solve('1 1\n5 8\n') == '8'
    assert solve('2 1\n8 12\n6 11\n') == '19'
    assert solve('2 1\n6 7\n5 7\n') == '13'
    assert solve('2 1\n5 7\n6 7\n') == '13'
    assert solve('2 1\n7 8\n3 6\n') == '13'
    assert solve('2 1\n9 10\n5 8\n') == '17'
    assert solve('2 1\n3 6\n7 8\n') == '13'
    assert solve('1 0\n10 20\n') == '10'
    assert solve('2 1\n99 100\n3 6\n') == '105'
    assert solve('4 2\n2 10\n3 10\n9 9\n5 10\n') == '27'
    assert solve('2 1\n3 4\n2 8\n') == '7'
    assert solve('50 2\n74 90\n68 33\n49 88\n52 13\n73 21\n77 63\n27 62\n8 52\n60 57\n42 83\n98 15\n79 11\n77 46\n55 91\n72 100\n70 86\n50 51\n57 39\n20 54\n64 95\n66 22\n79 64\n31 28\n11 89\n1 36\n13 4\n75 62\n16 62\n100 35\n43 96\n97 54\n86 33\n62 63\n94 24\n19 6\n20 58\n38 38\n11 76\n70 40\n44 24\n32 96\n28 100\n62 45\n41 68\n90 52\n16 0\n98 32\n81 79\n67 82\n28 2\n') == '1889'
    assert solve('2 1\n10 5\n2 4\n') == '9'
    assert solve('2 1\n50 51\n30 40\n') == '90'
    assert solve('3 2\n5 10\n5 10\n7 9\n') == '27'
    assert solve('3 1\n1000 1000\n50 100\n2 2\n') == '1102'
    assert solve('2 1\n2 4\n12 12\n') == '16'
    assert solve('2 1\n4 4\n1 2\n') == '6'
    print('OK')

if __name__ == '__main__':
    main()
