import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10 6 100\n17 5\n') == '4\nSTRIKE\nHEAL\nSTRIKE\nSTRIKE\n'
    assert solve('11 6 100\n12 5\n') == '2\nSTRIKE\nSTRIKE\n'
    assert solve('25 27 91\n10 87\n') == '1\nSTRIKE\n'
    assert solve('79 4 68\n9 65\n') == '21\nSTRIKE\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nSTRIKE\nSTRIKE\n'
    assert solve('9 1 20\n4 19\n') == '53\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nSTRIKE\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nSTRIKE\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nSTRIKE\nSTRIKE\n'
    assert solve('6 6 100\n12 5\n') == '2\nSTRIKE\nSTRIKE\n'
    assert solve('9 76 78\n86 69\n') == '9\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nHEAL\nSTRIKE\nSTRIKE\n'
    assert solve('62 21 10\n47 2\n') == '3\nSTRIKE\nSTRIKE\nSTRIKE\n'
    assert solve('4 1 2\n10 1\n') == '16\nSTRIKE\nSTRIKE\nSTRIKE\nHEAL\nSTRIKE\nHEAL\nSTRIKE\nHEAL\nSTRIKE\nHEAL\nSTRIKE\nHEAL\nSTRIKE\nHEAL\nSTRIKE\nSTRIKE\n'
    assert solve('1 1 2\n3 1\n') == '5\nHEAL\nSTRIKE\nHEAL\nSTRIKE\nSTRIKE\n'
    assert solve('14 5 2\n99 1\n') == '26\nSTRIKE\nSTRIKE\nSTRIKE\nSTRIKE\nSTRIKE\nSTRIKE\nSTRIKE\nSTRIKE\nSTRIKE\nSTRIKE\nSTRIKE\nSTRIKE\nSTRIKE\nHEAL\nSTRIKE\nHEAL\nSTRIKE\nHEAL\nSTRIKE\nHEAL\nSTRIKE\nHEAL\nSTRIKE\nHEAL\nSTRIKE\nSTRIKE\n'
    assert solve('20 1 5\n8 4\n') == '17\nSTRIKE\nSTRIKE\nSTRIKE\nSTRIKE\nHEAL\nSTRIKE\nHEAL\nHEAL\nHEAL\nHEAL\nSTRIKE\nHEAL\nHEAL\nHEAL\nHEAL\nSTRIKE\nSTRIKE\n'
    assert solve('12 12 19\n83 8\n') == '11\nSTRIKE\nHEAL\nSTRIKE\nHEAL\nSTRIKE\nSTRIKE\nHEAL\nSTRIKE\nHEAL\nSTRIKE\nSTRIKE\n'
    assert solve('5 12 11\n4 2\n') == '1\nSTRIKE\n'
    assert solve('34 14 18\n74 14\n') == '16\nSTRIKE\nSTRIKE\nHEAL\nHEAL\nHEAL\nSTRIKE\nHEAL\nHEAL\nHEAL\nSTRIKE\nHEAL\nHEAL\nHEAL\nHEAL\nSTRIKE\nSTRIKE\n'
    print('OK')

if __name__ == '__main__':
    main()
