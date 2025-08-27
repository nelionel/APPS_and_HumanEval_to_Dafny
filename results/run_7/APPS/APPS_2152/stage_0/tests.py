import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 3\n2 2\n3 1\n') == '10\n'
    assert solve('3\n1 3\n2 1\n3 2\n') == '8\n'
    assert solve('1\n39 52\n') == '2028\n'
    assert solve('2\n25 56\n94 17\n') == '2998\n'
    assert solve('5\n39 21\n95 89\n73 90\n9 55\n85 32\n') == '6321\n'
    assert solve('12\n70 11\n74 27\n32 11\n26 83\n57 18\n97 28\n75 43\n75 21\n84 29\n16 2\n89 63\n21 88\n') == '6742\n'
    assert solve('2\n100 68\n38 80\n') == '9384\n'
    print('OK')

if __name__ == '__main__':
    main()
