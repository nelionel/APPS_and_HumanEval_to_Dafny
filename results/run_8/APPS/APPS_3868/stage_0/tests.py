import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 6 5\n1 1 0 5000\n3 2 0 5500\n2 2 0 6000\n15 0 2 9000\n9 0 1 7000\n8 0 2 6500\n') == '24500\n'
    assert solve('2 4 5\n1 2 0 5000\n2 1 0 4500\n2 1 0 3000\n8 0 1 6000\n') == '-1\n'
    assert solve('2 5 5\n1 1 0 1\n2 2 0 100\n3 2 0 10\n9 0 1 1000\n10 0 2 10000\n') == '11011\n'
    assert solve('2 4 5\n1 1 0 1\n2 2 0 10\n8 0 1 100\n9 0 2 1000\n') == '1111\n'
    assert solve('1 2 1\n10 1 0 16\n20 0 1 7\n') == '23\n'
    assert solve('1 2 10\n20 0 1 36\n10 1 0 28\n') == '-1\n'
    assert solve('1 2 9\n20 0 1 97\n10 1 0 47\n') == '144\n'
    assert solve('2 4 1\n20 0 1 72\n21 0 2 94\n9 2 0 43\n10 1 0 91\n') == '300\n'
    assert solve('2 4 10\n20 0 1 7\n9 2 0 32\n10 1 0 27\n21 0 2 19\n') == '-1\n'
    assert solve('2 4 9\n10 1 0 22\n21 0 2 92\n9 2 0 29\n20 0 1 37\n') == '180\n'
    assert solve('3 6 1\n10 1 0 62\n8 3 0 83\n20 0 1 28\n22 0 3 61\n21 0 2 61\n9 2 0 75\n') == '370\n'
    assert solve('3 6 10\n22 0 3 71\n20 0 1 57\n8 3 0 42\n10 1 0 26\n9 2 0 35\n21 0 2 84\n') == '-1\n'
    assert solve('3 6 9\n10 1 0 93\n20 0 1 26\n8 3 0 51\n22 0 3 90\n21 0 2 78\n9 2 0 65\n') == '403\n'
    assert solve('4 8 1\n9 2 0 3\n22 0 3 100\n20 0 1 40\n10 1 0 37\n23 0 4 49\n7 4 0 53\n21 0 2 94\n8 3 0 97\n') == '473\n'
    assert solve('4 8 10\n8 3 0 65\n21 0 2 75\n7 4 0 7\n23 0 4 38\n20 0 1 27\n10 1 0 33\n22 0 3 91\n9 2 0 27\n') == '-1\n'
    assert solve('4 8 9\n8 3 0 61\n9 2 0 94\n23 0 4 18\n21 0 2 19\n20 0 1 52\n10 1 0 68\n22 0 3 5\n7 4 0 59\n') == '376\n'
    assert solve('5 10 1\n24 0 5 61\n22 0 3 36\n8 3 0 7\n21 0 2 20\n6 5 0 23\n20 0 1 28\n23 0 4 18\n9 2 0 40\n7 4 0 87\n10 1 0 8\n') == '328\n'
    assert solve('5 10 10\n24 0 5 64\n23 0 4 17\n20 0 1 91\n9 2 0 35\n21 0 2 4\n22 0 3 51\n6 5 0 69\n7 4 0 46\n8 3 0 92\n10 1 0 36\n') == '-1\n'
    assert solve('5 10 9\n22 0 3 13\n9 2 0 30\n24 0 5 42\n21 0 2 33\n23 0 4 36\n20 0 1 57\n10 1 0 39\n8 3 0 68\n7 4 0 85\n6 5 0 35\n') == '438\n'
    assert solve('1 10 1\n278 1 0 4\n208 1 0 4\n102 0 1 9\n499 0 1 7\n159 0 1 8\n218 1 0 6\n655 0 1 5\n532 1 0 6\n318 0 1 6\n304 1 0 7\n') == '9\n'
    print('OK')

if __name__ == '__main__':
    main()
