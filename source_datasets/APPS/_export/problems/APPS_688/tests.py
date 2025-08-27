import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('42\n23454\n') == '2\n'
    assert solve('169\n12118999\n') == '1\n'
    assert solve('1\n1\n') == '1\n'
    assert solve('7\n777\n') == '3\n'
    assert solve('18\n8118\n') == '2\n'
    assert solve('33\n33333333\n') == '4\n'
    assert solve('1780\n8170880870810081711018110878070777078711\n') == '10\n'
    assert solve('2\n5255\n') == '4\n'
    assert solve('5\n22252\n') == '5\n'
    assert solve('9\n666969\n') == '6\n'
    assert solve('6\n9669969\n') == '7\n'
    assert solve('25\n52\n') == '1\n'
    assert solve('2591\n5291\n') == '1\n'
    assert solve('9697\n979966799976\n') == '3\n'
    assert solve('5518\n22882121\n') == '2\n'
    assert solve('533\n355233333332\n') == '4\n'
    assert solve('2569\n9592525295556669222269569596622566529699\n') == '10\n'
    assert solve('2559\n5252555622565626\n') == '4\n'
    assert solve('555\n225225252222255\n') == '5\n'
    assert solve('266\n565596629695965699\n') == '6\n'
    print('OK')

if __name__ == '__main__':
    main()
