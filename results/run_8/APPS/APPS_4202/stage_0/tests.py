import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2020 2040\n') == '2\n'
    assert solve('4 5\n') == '20\n'
    assert solve('1090 1091\n') == '2018\n'
    assert solve('1999997173 1999999190\n') == '0\n'
    assert solve('0 2000000000\n') == '0\n'
    assert solve('1999999262 1999999281\n') == '2\n'
    assert solve('1999999264 1999999270\n') == '26\n'
    assert solve('1999999266 1999999276\n') == '18\n'
    assert solve('1999999218 1999999237\n') == '5\n'
    assert solve('1999999216 1999999234\n') == '650\n'
    assert solve('1999998628 1999999087\n') == '1\n'
    assert solve('1999998773 1999998935\n') == '1\n'
    assert solve('937959764 1019241858\n') == '0\n'
    assert solve('491259007 577184028\n') == '0\n'
    assert solve('332701087 1753412895\n') == '0\n'
    assert solve('1355246717 1356240929\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
