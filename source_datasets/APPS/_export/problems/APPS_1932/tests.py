import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\nIcosahedron\nCube\nTetrahedron\nDodecahedron\n') == '42\n'
    assert solve('3\nDodecahedron\nOctahedron\nOctahedron\n') == '28\n'
    assert solve('25\nIcosahedron\nOctahedron\nTetrahedron\nDodecahedron\nCube\nIcosahedron\nOctahedron\nCube\nTetrahedron\nIcosahedron\nIcosahedron\nTetrahedron\nOctahedron\nDodecahedron\nIcosahedron\nOctahedron\nIcosahedron\nTetrahedron\nDodecahedron\nTetrahedron\nOctahedron\nCube\nCube\nDodecahedron\nTetrahedron\n') == '256\n'
    assert solve('1\nTetrahedron\n') == '4\n'
    assert solve('1\nCube\n') == '6\n'
    assert solve('1\nOctahedron\n') == '8\n'
    assert solve('1\nDodecahedron\n') == '12\n'
    assert solve('1\nIcosahedron\n') == '20\n'
    assert solve('28\nOctahedron\nDodecahedron\nOctahedron\nOctahedron\nDodecahedron\nIcosahedron\nIcosahedron\nDodecahedron\nDodecahedron\nDodecahedron\nCube\nDodecahedron\nCube\nTetrahedron\nCube\nCube\nTetrahedron\nDodecahedron\nDodecahedron\nDodecahedron\nIcosahedron\nIcosahedron\nDodecahedron\nIcosahedron\nDodecahedron\nDodecahedron\nIcosahedron\nIcosahedron\n') == '340\n'
    print('OK')

if __name__ == '__main__':
    main()
