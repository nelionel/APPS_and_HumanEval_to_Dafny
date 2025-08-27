import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('atcoderregularcontest\n') == 'b\n'
    assert solve('abcdefghijklmnopqrstuvwxyz\n') == 'None\n'
    assert solve('fajsonlslfepbjtsaayxbymeskptcumtwrmkkinjxnnucagfrg\n') == 'd\n'
    print('OK')

if __name__ == '__main__':
    main()
