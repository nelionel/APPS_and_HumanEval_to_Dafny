import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 3\n') == '9\n'
    assert solve('3 2\n') == '8\n'
    assert solve('5 0\n') == '10\n'
    assert solve('4 2\n') == '9\n'
    assert solve('0 1000000\n') == '3000000\n'
    assert solve('1000000 1\n') == '2000000\n'
    assert solve('1083 724\n') == '2710\n'
    assert solve('1184 868\n') == '3078\n'
    assert solve('1285 877\n') == '3243\n'
    assert solve('820189 548173\n') == '2052543\n'
    assert solve('968867 651952\n') == '2431228\n'
    assert solve('817544 553980\n') == '2057286\n'
    assert solve('813242 543613\n') == '2035282\n'
    assert solve('961920 647392\n') == '2413968\n'
    assert solve('825496 807050\n') == '2448819\n'
    assert solve('974174 827926\n') == '2703150\n'
    assert solve('969872 899794\n') == '2804499\n'
    assert solve('818549 720669\n') == '2308827\n'
    assert solve('967227 894524\n') == '2792626\n'
    assert solve('185253 152723\n') == '506964\n'
    print('OK')

if __name__ == '__main__':
    main()
