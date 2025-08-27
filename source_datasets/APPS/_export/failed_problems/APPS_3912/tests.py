import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\naabaac\n') == '2\naba aca '
    assert solve('8\n0rTrT022\n') == '1\n02TrrT20 '
    assert solve('2\naA\n') == '2\na A \n'
    assert solve('1\ns\n') == '1\ns \n'
    assert solve('10\n6IIC6CCIIC\n') == '1\n6CCIIIICC6 '
    assert solve('20\nqqqoqqoqMoqMMMqqMMqM\n') == '4\nMMMMM oqoqo qqMqq qqMqq '
    assert solve('45\nf3409ufEFU32rfsFJSKDFJ234234ASkjffjsdfsdfsj33\n') == '15\n202 323 343 393 4A4 FDF JEJ SFS dKd fUf fff fjf jkj srs sus '
    assert solve('30\n8M8MMMMMlrMlMMrMMllMMrllMMrMrl\n') == '2\n8MMMMMMlMMMMMM8 MMlllrrrrrlllMM '
    assert solve('40\nTddTddddTddddddTdddTdddddddddddddddddddd\n') == '8\nddTdd ddddd ddTdd ddTdd ddTdd ddTdd ddddd ddddd '
    assert solve('45\nRRNRRRRRRRRRNRRRRRRRRRRRRRRNRRRRRRRRRRRNRRRRR\n') == '1\nNNRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRNN '
    assert solve('115\nz9c2f5fxz9z999c9z999f9f9x99559f5Vf955c59E9ccz5fcc99xfzcEx29xuE55f995u592xE58Exc9zVff885u9cf59cV5xc999fx5x55u992fx9x\n') == '5\n22555555555555555555522 89999999999899999999998 999999EEVccEccVEE999999 ccccfffffffVfffffffcccc uuxxxxxxzzzzzzzxxxxxxuu '
    assert solve('1\nz\n') == '1\nz \n'
    assert solve('2\nff\n') == '1\nff '
    assert solve('2\n9E\n') == '2\n9 E \n'
    assert solve('3\nRRR\n') == '1\nRRR '
    assert solve('3\n001\n') == '1\n010 '
    assert solve('3\n011\n') == '1\n101 '
    assert solve('3\n101\n') == '1\n101 '
    assert solve('3\n110\n') == '1\n101 '
    assert solve('3\n111\n') == '1\n111 '
    print('OK')

if __name__ == '__main__':
    main()
