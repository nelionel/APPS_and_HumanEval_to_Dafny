import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 38\n5 2 5\n') == '10\n'
    assert solve('5 21\n2 4 100 2 6\n') == '6\n'
    assert solve('1 53\n1\n') == '53\n'
    assert solve('2 50\n40 15\n') == '1\n'
    assert solve('5 17\n2 4 2 4 4\n') == '5\n'
    assert solve('10 25\n2 2 5 1 5 4 5 5 5 1\n') == '8\n'
    assert solve('1 192608170\n1\n') == '192608170\n'
    assert solve('78 74\n20194 1621 21498 13827 31277 19791 6583 13579 11160 20419 26490 160 3450 12925 9073 10381 27009 27968 10209 6478 18504 15371 32608 14197 12075 13723 12612 19020 28762 11057 12891 31164 16684 13717 19933 25453 2742 4955 6814 2863 10397 15461 20616 10905 2600 20137 4681 9199 27033 14388 32585 7241 3518 17007 8671 242 18883 25250 3524 31759 12106 29622 17096 7297 9917 15679 10179 13580 25059 27578 12751 14008 23730 24082 2996 2679 24677 27754\n') == '0\n'
    assert solve('1 1\n10\n') == '0\n'
    assert solve('2 6\n1 3\n') == '4\n'
    assert solve('3 38\n39 39 39\n') == '0\n'
    assert solve('2 11\n1 2\n') == '8\n'
    assert solve('15 32767\n1 1 2 4 8 16 32 64 128 256 512 1024 2048 4096 8192\n') == '120\n'
    assert solve('2 2\n1 2\n') == '2\n'
    assert solve('8 1492858498\n39 13488 107 963 63 16 17105 248\n') == '372904\n'
    assert solve('7 1605798382\n47 570 10859 4 30749 38 1617\n') == '256176\n'
    assert solve('8 1790141349\n56208 15576 259 11096 632 2 83 940\n') == '168910\n'
    assert solve('1 1\n2\n') == '0\n'
    assert solve('11 618\n33 17 17 39 26 2 11 1 33 22 44\n') == '34\n'
    assert solve('7 1485757327\n314 91 80 47790 2 745 237\n') == '211176\n'
    print('OK')

if __name__ == '__main__':
    main()
