import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n2\n4\n8\n9\n15\n') == 'Yay!\n'
    assert solve('15\n18\n26\n35\n36\n18\n') == ':(\n'
    assert solve('0\n7\n9\n52\n123\n123\n') == 'Yay!\n'
    assert solve('4\n6\n13\n47\n85\n61\n') == ':(\n'
    assert solve('5\n12\n29\n46\n75\n69\n') == ':(\n'
    assert solve('25\n26\n27\n28\n29\n91\n') == 'Yay!\n'
    assert solve('2\n22\n25\n32\n35\n9\n') == ':(\n'
    assert solve('2\n22\n25\n32\n35\n10\n') == ':(\n'
    assert solve('6\n13\n29\n48\n105\n100\n') == 'Yay!\n'
    print('OK')

if __name__ == '__main__':
    main()
