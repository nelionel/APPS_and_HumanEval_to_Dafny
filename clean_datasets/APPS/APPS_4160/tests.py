import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('103\n') == '3\n'
    assert solve('1000000000000000000\n') == '3760\n'
    assert solve('1333333333\n') == '1706\n'
    assert solve('822981260158260822\n') == '3740\n'
    assert solve('28316250877914975\n') == '3402\n'
    assert solve('779547116602436626\n') == '3735\n'
    assert solve('578223540024980345\n') == '3705\n'
    assert solve('335408917861649372\n') == '3650\n'
    assert solve('150803184066\n') == '2181\n'
    assert solve('2008788901\n') == '1747\n'
    assert solve('216775\n') == '829\n'
    assert solve('1370215563451285\n') == '3097\n'
    assert solve('26905821209324\n') == '2702\n'
    assert solve('49588807\n') == '1375\n'
    assert solve('11806979921\n') == '1926\n'
    assert solve('397\n') == '183\n'
    assert solve('374668\n') == '885\n'
    assert solve('974755271730884810\n') == '3758\n'
    print('OK')

if __name__ == '__main__':
    main()
