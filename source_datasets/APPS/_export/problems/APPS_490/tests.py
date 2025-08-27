import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n') == '2'
    assert solve('4\n') == '5'
    assert solve('10\n') == '11'
    assert solve('10000000000\n') == '10000000001'
    assert solve('1234567891\n') == '617283946'
    assert solve('7509213957\n') == '3754606979'
    assert solve('99999999999999999\n') == '50000000000000000'
    assert solve('21\n') == '11'
    assert solve('712394453192\n') == '712394453193'
    assert solve('172212168\n') == '172212169'
    assert solve('822981260158260519\n') == '411490630079130260'
    assert solve('28316250877914571\n') == '14158125438957286'
    assert solve('779547116602436424\n') == '779547116602436425'
    assert solve('578223540024979436\n') == '578223540024979437'
    assert solve('335408917861648766\n') == '335408917861648767'
    assert solve('74859962623690078\n') == '74859962623690079'
    assert solve('252509054433933439\n') == '126254527216966720'
    assert solve('760713016476190622\n') == '760713016476190623'
    assert solve('919845426262703496\n') == '919845426262703497'
    assert solve('585335723211047194\n') == '585335723211047195'
    print('OK')

if __name__ == '__main__':
    main()
