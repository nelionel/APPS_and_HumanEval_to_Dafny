import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1\n.\n') == 'B\n'
    assert solve('2 2\n..\n..\n') == 'BW\nWB\n'
    assert solve('3 3\n.-.\n---\n--.\n') == 'B-B\n---\n--B\n'
    assert solve('4 4\n....\n....\n....\n....\n') == 'BWBW\nWBWB\nBWBW\nWBWB\n'
    assert solve('3 1\n-\n.\n.\n') == '-\nW\nB\n'
    assert solve('8 35\n......................-............\n...-..........-........-...........\n...........-.......................\n-..................................\n...................................\n...........-............-.........-\n.........-.........-.--............\n.........................-.........\n') == 'BWBWBWBWBWBWBWBWBWBWBW-WBWBWBWBWBWB\nWBW-WBWBWBWBWB-BWBWBWBW-WBWBWBWBWBW\nBWBWBWBWBWB-BWBWBWBWBWBWBWBWBWBWBWB\n-BWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBW\nBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWBWB\nWBWBWBWBWBW-WBWBWBWBWBWB-BWBWBWBWB-\nBWBWBWBWB-BWBWBWBWB-B--WBWBWBWBWBWB\nWBWBWBWBWBWBWBWBWBWBWBWBW-WBWBWBWBW\n'
    assert solve('11 11\n-----------\n-----------\n-----------\n-----------\n-----------\n-----------\n-----------\n-----------\n-----------\n-----------\n-----------\n') == '-----------\n-----------\n-----------\n-----------\n-----------\n-----------\n-----------\n-----------\n-----------\n-----------\n-----------\n'
    assert solve('1 20\n-..-----...---.-....\n') == '-WB-----BWB---B-BWBW\n'
    assert solve('1 1\n-\n') == '-\n'
    assert solve('2 5\n.....\n.....\n') == 'BWBWB\nWBWBW\n'
    assert solve('2 3\n...\n...\n') == 'BWB\nWBW\n'
    assert solve('3 5\n.....\n.....\n.....\n') == 'BWBWB\nWBWBW\nBWBWB\n'
    assert solve('3 3\n...\n...\n...\n') == 'BWB\nWBW\nBWB\n'
    assert solve('4 3\n...\n...\n...\n...\n') == 'BWB\nWBW\nBWB\nWBW\n'
    assert solve('4 2\n..\n..\n..\n..\n') == 'BW\nWB\nBW\nWB\n'
    assert solve('5 1\n.\n.\n.\n.\n.\n') == 'B\nW\nB\nW\nB\n'
    print('OK')

if __name__ == '__main__':
    main()
