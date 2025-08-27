import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 2\n9 9\n10 8\n5 3\n4 3\n') == '5\n'
    assert solve('2 4\n1 2 3 4\n10 3 7 3\n') == '0\n'
    assert solve('6 1\n3\n6\n2\n5\n1\n4\n') == '3\n'
    assert solve('1 2\n11 21\n') == '10\n'
    assert solve('3 2\n85 6\n64 71\n1 83\n') == '21\n'
    assert solve('2 3\n63 26 69\n24 23 30\n') == '3\n'
    assert solve('3 3\n51 64 90\n98 38 80\n91 7 54\n') == '10\n'
    assert solve('16 1\n1\n1\n100\n100\n100\n1\n100\n100\n1\n100\n1\n100\n1\n1\n1\n100\n') == '99\n'
    assert solve('2 1\n21\n11\n') == '10\n'
    assert solve('3 2\n1 101\n2 102\n3 103\n') == '1\n'
    assert solve('5 5\n69 69 69 69 69\n69 69 69 69 69\n69 69 69 69 69\n69 69 69 69 69\n69 69 69 69 69\n') == '0\n'
    assert solve('5 5\n420 420 420 420 420\n420 420 420 420 420\n420 420 420 420 420\n420 420 420 420 420\n420 420 420 420 420\n') == '0\n'
    assert solve('5 5\n1337 1337 1337 1337 1337\n1337 1337 1337 1337 1337\n1337 1337 1337 1337 1337\n1337 1337 1337 1337 1337\n1337 1337 1337 1337 1337\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
