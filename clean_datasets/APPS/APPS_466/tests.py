import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 10\n7 2\n1\n') == '2\n'
    assert solve('2 2\n2 1\n2\n') == '0\n'
    assert solve('8 9\n2 2\n3\n') == '8\n'
    assert solve('5 5\n8 8\n7\n') == '40\n'
    assert solve('1 8\n8 10\n8\n') == '9\n'
    assert solve('5 7\n9 1\n8\n') == '5\n'
    assert solve('35 28\n35 60\n44\n') == '2065\n'
    assert solve('19 76\n91 91\n87\n') == '1729\n'
    assert solve('20 38\n38 70\n58\n') == '1380\n'
    assert solve('2 81\n3 39\n45\n') == '48\n'
    assert solve('7 63\n18 69\n30\n') == '476\n'
    assert solve('89 69\n57 38\n15\n') == '3382\n'
    assert solve('3 30\n10 83\n57\n') == '234\n'
    assert solve('100 3\n93 23\n98\n') == '2200\n'
    assert solve('2 78\n21 24\n88\n') == '40\n'
    assert solve('40 80\n4 31\n63\n') == '640\n'
    assert solve('1 48\n89 76\n24\n') == '76\n'
    assert solve('5 25\n13 76\n86\n') == '350\n'
    assert solve('23 86\n83 88\n62\n') == '2024\n'
    assert solve('1 93\n76 40\n39\n') == '40\n'
    print('OK')

if __name__ == '__main__':
    main()
