import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 3\nxyabd\n') == '29'
    assert solve('7 4\nproblem\n') == '34'
    assert solve('2 2\nab\n') == '-1'
    assert solve('12 1\nabaabbaaabbb\n') == '1'
    assert solve('50 13\nqwertyuiopasdfghjklzxcvbnmaaaaaaaaaaaaaaaaaaaaaaaa\n') == '169'
    assert solve('50 14\nqwertyuiopasdfghjklzxcvbnmaaaaaaaaaaaaaaaaaaaaaaaa\n') == '-1'
    assert solve('1 1\na\n') == '1'
    assert solve('50 1\naaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n') == '1'
    assert solve('50 2\naaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n') == '-1'
    assert solve('13 13\nuwgmkyqeiaocs\n') == '169'
    assert solve('13 13\nhzdxpbfvrltnj\n') == '182'
    assert solve('1 1\nn\n') == '14'
    assert solve('10 8\nsmzeblyjqw\n') == '113'
    assert solve('20 20\ntzmvhskkyugkuuxpvtbh\n') == '-1'
    assert solve('30 15\nwjzolzzkfulwgioksfxmcxmnnjtoav\n') == '-1'
    assert solve('40 30\nxumfrflllrrgswehqtsskefixhcxjrxbjmrpsshv\n') == '-1'
    assert solve('50 31\nahbyyoxltryqdmvenemaqnbakglgqolxnaifnqtoclnnqiabpz\n') == '-1'
    assert solve('10 7\niuiukrxcml\n') == '99'
    assert solve('38 2\nvjzarfykmrsrvwbwfwldsulhxtykmjbnwmdufa\n') == '5'
    assert solve('12 6\nfwseyrarkwcd\n') == '61'
    print('OK')

if __name__ == '__main__':
    main()
