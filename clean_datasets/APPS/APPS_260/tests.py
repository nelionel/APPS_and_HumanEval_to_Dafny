import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1\n') == '1\n'
    assert solve('3 2\n') == '5\n'
    assert solve('3 3\n') == '7\n'
    assert solve('1 11\n') == '1024\n'
    assert solve('4 20\n') == '983040\n'
    assert solve('45902564 24\n') == '6406200698\n'
    assert solve('330 8\n') == '2033\n'
    assert solve('10 10\n') == '1023\n'
    assert solve('0 2\n') == '1\n'
    assert solve('1000000 55\n') == '504262282264444927\n'
    assert solve('1 60\n') == '576460752303423488\n'
    assert solve('1000000000 52\n') == '542648557841154044\n'
    assert solve('101628400788615604 30\n') == '999999999999995905\n'
    assert solve('101628400798615604 31\n') == '981546175132942729\n'
    assert solve('55 55\n') == '36028797018963967\n'
    assert solve('14240928 10\n') == '999948289\n'
    assert solve('1000000000 10\n') == '38209103398929\n'
    assert solve('1111111 11\n') == '7734675\n'
    assert solve('10000000000000000 35\n') == '247948501945678280\n'
    assert solve('0 19\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
