import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n') == '9\n'
    assert solve('4\n') == '56\n'
    assert solve('10\n') == '30052700\n'
    assert solve('1\n') == '1\n'
    assert solve('2\n') == '2\n'
    assert solve('5\n') == '395\n'
    assert solve('1248\n') == '686352902\n'
    assert solve('1000000\n') == '549766631\n'
    assert solve('6\n') == '3084\n'
    assert solve('7\n') == '26621\n'
    assert solve('8\n') == '253280\n'
    assert solve('9\n') == '2642391\n'
    assert solve('11\n') == '370496489\n'
    assert solve('12\n') == '931982044\n'
    assert solve('13\n') == '374389005\n'
    assert solve('14\n') == '581256780\n'
    assert solve('15\n') == '707162431\n'
    assert solve('16\n') == '920404470\n'
    assert solve('17\n') == '661156189\n'
    assert solve('18\n') == '703142699\n'
    print('OK')

if __name__ == '__main__':
    main()
