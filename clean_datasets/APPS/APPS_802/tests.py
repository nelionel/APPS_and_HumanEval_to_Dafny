import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\nAaA\n') == '2\n'
    assert solve('7\nbcAAcbc\n') == '3\n'
    assert solve('6\naaBCCe\n') == '5\n'
    assert solve('1\nA\n') == '1\n'
    assert solve('1\ng\n') == '1\n'
    assert solve('52\nabcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ\n') == '52\n'
    assert solve('2\nAA\n') == '1\n'
    assert solve('4\nqqqE\n') == '2\n'
    assert solve('10\nrrrrroooro\n') == '2\n'
    assert solve('15\nOCOCCCCiCOCCCOi\n') == '3\n'
    assert solve('20\nVEVnVVnWnVEVVnEVBEWn\n') == '5\n'
    assert solve('25\ncpcyPPjPPcPPPPcppPcPpppcP\n') == '6\n'
    assert solve('30\nsssssAsesssssssssssssessssssss\n') == '3\n'
    assert solve('35\ngdXdddgddddddddggggXdbgdggdgddddddb\n') == '4\n'
    assert solve('40\nIgsggIiIggzgigIIiiIIIiIgIggIzgIiiiggggIi\n') == '9\n'
    assert solve('45\neteeeeeteaattaeetaetteeettoetettteyeteeeotaae\n') == '9\n'
    assert solve('50\nlUlUllUlUllllUllllUllllUlUlllUlllUlllllUUlllUUlkUl\n') == '3\n'
    assert solve('55\nAAAAASAAAASAASAAAAAAAAAAAAASAAAAAAAAAAAAAAAASAAAAAAAAAA\n') == '2\n'
    assert solve('60\nRRRrSRRRRRRRRRSSRRRSRRRRRRRRrRSRRRRRRRRRRRRRRSRRRRRSSRSRrRRR\n') == '3\n'
    assert solve('65\nhhMhMhhhhhhhhhhhMhhMMMhhhhBhhhhMhhhhMhhhhhMhhhBhhhhhhhhhhBhhhhhhh\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
