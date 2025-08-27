import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 9\n') == '3\n'
    assert solve('5 8\n') == '0\n'
    assert solve('2 12\n') == '27\n'
    assert solve('1 8\n') == '120\n'
    assert solve('1 9\n') == '252\n'
    assert solve('1000000000 1000000000\n') == '1\n'
    assert solve('1000000000 1\n') == '0\n'
    assert solve('1 1000000000\n') == '824916815\n'
    assert solve('1 223092870\n') == '521342052\n'
    assert solve('1 1\n') == '1\n'
    assert solve('1 994593600\n') == '558135120\n'
    assert solve('1 425613469\n') == '455729363\n'
    assert solve('495219 444706662\n') == '115165527\n'
    assert solve('9357 18255507\n') == '745979764\n'
    assert solve('741547455 471761895\n') == '0\n'
    assert solve('225 315096300\n') == '413133630\n'
    assert solve('183612440 509579899\n') == '0\n'
    assert solve('231096994 462193988\n') == '1\n'
    assert solve('34601 35742833\n') == '60054095\n'
    assert solve('417485019 230941257\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
