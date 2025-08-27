import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 3 2\n1\n2\n3\n4\n') == 'Vanya\nVova\nVanya\nBoth\n'
    assert solve('2 1 1\n1\n2\n') == 'Both\nBoth\n'
    assert solve('7 5 20\n26\n27\n28\n29\n30\n31\n32\n') == 'Vova\nVova\nVova\nBoth\nBoth\nVova\nVova\n'
    assert solve('10 10 1\n1\n2\n3\n4\n5\n6\n7\n8\n9\n10\n') == 'Vanya\nVanya\nVanya\nVanya\nVanya\nVanya\nVanya\nVanya\nVanya\nBoth\n'
    assert solve('10 1 10\n1\n2\n3\n4\n5\n6\n7\n8\n9\n10\n') == 'Vova\nVova\nVova\nVova\nVova\nVova\nVova\nVova\nVova\nBoth\n'
    assert solve('1 999999 1000000\n1000000000\n') == 'Vanya\n'
    assert solve('5 5 6\n999999999\n999999998\n999999997\n999999996\n999999995\n') == 'Vova\nVanya\nVova\nVanya\nVova\n'
    assert solve('10 13 27\n3\n21\n23\n17\n15\n23\n16\n7\n24\n20\n') == 'Vanya\nVanya\nVova\nVova\nVanya\nVova\nVova\nVova\nVanya\nVova\n'
    assert solve('1 1 1\n1\n') == 'Both\n'
    assert solve('5 999999 1000000\n1999997\n1999998\n1999999\n2000000\n2000001\n') == 'Vova\nBoth\nBoth\nVova\nVanya\n'
    assert solve('5 999998 1000000\n999997\n999998\n999999\n1000000\n1000001\n') == 'Vova\nBoth\nBoth\nVova\nVanya\n'
    assert solve('20 5 15\n20\n21\n22\n23\n24\n25\n26\n27\n28\n29\n30\n31\n32\n33\n34\n35\n36\n37\n38\n39\n') == 'Both\nVova\nVova\nBoth\nBoth\nVova\nVova\nBoth\nBoth\nVova\nVova\nBoth\nBoth\nVova\nVova\nBoth\nBoth\nVova\nVova\nBoth\n'
    assert solve('11 22 33\n55\n56\n57\n58\n59\n60\n61\n62\n63\n64\n65\n') == 'Both\nVova\nVanya\nVova\nBoth\nBoth\nVova\nVanya\nVova\nBoth\nBoth\n'
    print('OK')

if __name__ == '__main__':
    main()
