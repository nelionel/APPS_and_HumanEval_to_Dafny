import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1\n2 1\n') == '0\n'
    assert solve('2 2\n1 3\n2 2\n') == '3\n'
    assert solve('4 3\n3 10\n2 7\n2 8\n1 1\n') == '10\n'
    assert solve('5 5\n3 5\n2 6\n3 2\n1 1\n1 6\n') == '13\n'
    assert solve('6 6\n1 6\n1 4\n1 8\n3 2\n3 2\n2 8\n') == '26\n'
    assert solve('6 12\n1 7\n1 10\n2 8\n1 2\n2 9\n3 5\n') == '41\n'
    assert solve('6 18\n3 3\n1 10\n2 10\n3 6\n1 3\n2 3\n') == '35\n'
    assert solve('20 25\n2 13\n3 11\n1 32\n1 43\n3 85\n1 14\n2 57\n1 54\n1 38\n2 96\n2 89\n3 64\n1 79\n2 73\n1 73\n2 34\n1 52\n1 79\n1 42\n3 34\n') == '990\n'
    assert solve('40 45\n2 82\n2 70\n2 48\n3 50\n2 15\n1 23\n1 80\n2 46\n1 20\n3 8\n3 81\n2 27\n1 59\n1 15\n3 95\n2 82\n2 40\n2 9\n2 61\n1 49\n2 5\n2 82\n1 55\n2 11\n1 26\n1 33\n1 2\n1 7\n3 57\n2 29\n1 59\n2 50\n3 63\n1 40\n1 99\n2 91\n2 39\n3 50\n1 75\n3 77\n') == '1605\n'
    assert solve('4 28\n2 2\n3 1\n3 10\n1 9\n') == '22\n'
    assert solve('10 5\n1 9\n1 8\n2 10\n3 4\n3 1\n2 2\n3 6\n1 1\n3 8\n2 2\n') == '28\n'
    assert solve('10 12\n3 7\n3 6\n3 8\n3 2\n1 9\n2 5\n2 1\n2 5\n2 10\n2 9\n') == '46\n'
    assert solve('1 29\n2 8\n') == '8\n'
    assert solve('10 2\n3 4\n3 5\n3 7\n1 10\n1 2\n1 2\n1 8\n3 2\n1 8\n3 3\n') == '18\n'
    assert solve('6 5\n3 1\n3 1\n1 2\n2 9\n3 10\n1 8\n') == '20\n'
    assert solve('4 2\n3 4\n3 8\n1 1\n1 4\n') == '5\n'
    assert solve('7 12\n2 10\n2 8\n2 1\n3 8\n3 8\n3 7\n1 7\n') == '41\n'
    assert solve('70 203\n1 105\n1 105\n1 105\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n3 300\n') == '20310\n'
    assert solve('10 6\n1 8\n1 10\n1 7\n2 9\n3 8\n1 8\n1 7\n1 4\n3 1\n3 8\n') == '44\n'
    assert solve('2 40\n1 10\n3 6\n') == '16\n'
    print('OK')

if __name__ == '__main__':
    main()
