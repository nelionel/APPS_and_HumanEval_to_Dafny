import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n90 90 90 90\n') == '0\n'
    assert solve('3\n100 100 160\n') == '40\n'
    assert solve('1\n360\n') == '360\n'
    assert solve('4\n170 30 150 10\n') == '0\n'
    assert solve('5\n10 10 10 10 320\n') == '280\n'
    assert solve('8\n45 45 45 45 45 45 45 45\n') == '0\n'
    assert solve('3\n120 120 120\n') == '120\n'
    assert solve('5\n110 90 70 50 40\n') == '40\n'
    assert solve('2\n170 190\n') == '20\n'
    assert solve('15\n25 25 25 25 25 25 25 25 25 25 25 25 25 25 10\n') == '10\n'
    assert solve('5\n30 60 180 60 30\n') == '0\n'
    assert solve('2\n359 1\n') == '358\n'
    assert solve('5\n100 100 30 100 30\n') == '40\n'
    assert solve('5\n36 34 35 11 244\n') == '128\n'
    assert solve('5\n96 94 95 71 4\n') == '18\n'
    assert solve('2\n85 275\n') == '190\n'
    assert solve('3\n281 67 12\n') == '202\n'
    assert solve('5\n211 113 25 9 2\n') == '62\n'
    assert solve('13\n286 58 6 1 1 1 1 1 1 1 1 1 1\n') == '212\n'
    assert solve('15\n172 69 41 67 1 1 1 1 1 1 1 1 1 1 1\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
