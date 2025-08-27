import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2 2\n1 2\n2 1\n') == '4\n'
    assert solve('4 10 9\n2 3\n1 1\n5 10\n9 11\n') == '56\n'
    assert solve('3 10 10\n6 6\n7 7\n20 5\n') == '0\n'
    assert solve('2 1 1\n1 1\n1 1\n') == '0\n'
    assert solve('2 1 2\n1 1\n1 1\n') == '2\n'
    assert solve('2 100 100\n100 100\n1 1\n') == '0\n'
    assert solve('2 100 100\n50 100\n100 50\n') == '10000\n'
    assert solve('2 100 100\n100 100\n87 72\n') == '0\n'
    assert solve('5 100 100\n100 100\n100 100\n100 100\n100 100\n100 100\n') == '0\n'
    assert solve('15 50 50\n9 36\n28 14\n77 74\n35 2\n20 32\n83 85\n47 3\n41 50\n21 7\n38 46\n17 6\n79 90\n91 83\n9 33\n24 11\n') == '2374\n'
    assert solve('15 100 100\n100 100\n100 100\n100 100\n42 58\n80 22\n100 100\n100 100\n100 100\n100 100\n100 100\n48 42\n100 100\n100 100\n100 100\n100 100\n') == '4452\n'
    assert solve('30 100 100\n60 34\n29 82\n89 77\n39 1\n100 100\n82 12\n57 87\n93 43\n78 50\n38 55\n37 9\n67 5\n100 100\n100 100\n82 47\n3 71\n100 100\n19 26\n25 94\n89 5\n100 100\n32 1\n100 100\n34 3\n40 99\n100 100\n36 12\n100 100\n100 100\n100 100\n') == '8958\n'
    assert solve('3 100 1\n1 50\n1 60\n1 30\n') == '90\n'
    assert solve('3 1 60\n1 40\n2 2\n20 1\n') == '60\n'
    assert solve('4 1 100\n1 25\n25 1\n1 25\n2 100\n') == '50\n'
    assert solve('1 100 50\n4 20\n') == '0\n'
    assert solve('2 2 4\n3 1\n2 2\n') == '0\n'
    assert solve('2 2 4\n2 3\n2 1\n') == '8\n'
    assert solve('2 4 2\n1 2\n2 3\n') == '8\n'
    assert solve('2 1 4\n1 2\n1 2\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
