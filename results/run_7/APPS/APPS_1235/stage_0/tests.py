import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n20\n2\n10 20\n') == '20 20'
    assert solve('3\n3 2 2\n5\n1 5 7 7 9\n') == '3 9'
    assert solve('4\n1 3 5 7\n4\n7 5 3 1\n') == '7 7'
    assert solve('1\n1\n10\n1 2 3 4 5 6 7 8 9 10\n') == '1 10'
    assert solve('1\n148\n1\n40\n') == '148 40'
    assert solve('4\n77 112 81 91\n8\n183 174 187 111 121 21 129 28\n') == '112 187'
    assert solve('10\n80 141 15 177 191 182 115 183 36 3\n20\n129 114 183 94 169 16 18 104 49 146 68 157 33 38 10 77 112 47 73 37\n') == '191 183'
    assert solve('20\n199 34 116 194 65 130 88 7 29 130 11 142 186 98 182 87 170 4 37 17\n40\n116 2 185 117 66 158 78 120 196 175 101 117 52 27 155 153 96 200 81 38 36 89 154 8 77 7 31 163 174 189 126 155 111 115 199 2 25 5 150 5\n') == '199 200'
    assert solve('52\n197 90 23 11 63 198 24 132 68 58 195 100 101 120 96 77 132 155 62 197 170 117 189 160 194 106 172 124 180 75 124 51 51 93 186 93 79 111 161 67 84 183 150 125 25 46 106 29 170 175 4 122\n18\n95 28 20 190 75 89 193 152 53 79 100 3 154 42 67 5 137 60\n') == '198 193'
    assert solve('1\n101\n1\n101\n') == '101 101'
    assert solve('2\n1 4\n3\n5 1 1\n') == '4 5'
    assert solve('1\n1\n2\n2 1\n') == '1 2'
    assert solve('5\n1 2 3 4 5\n1\n1\n') == '5 1'
    assert solve('1\n200\n1\n200\n') == '200 200'
    assert solve('3\n1 2 3\n1\n1\n') == '3 1'
    assert solve('1\n1\n3\n1 2 1\n') == '1 2'
    assert solve('1\n1\n3\n3 2 1\n') == '1 3'
    assert solve('5\n1 2 3 4 5\n3\n7 1 2\n') == '5 7'
    assert solve('3\n1 2 3\n4\n2 3 4 1\n') == '3 4'
    assert solve('3\n1 2 3\n4\n1 1 4 1\n') == '3 4'
    print('OK')

if __name__ == '__main__':
    main()
