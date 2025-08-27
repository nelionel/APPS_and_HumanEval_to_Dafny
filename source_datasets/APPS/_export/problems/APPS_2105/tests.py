import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10 12\nsin im gye gap eul byeong jeong mu gi gyeong\nyu sul hae ja chuk in myo jin sa o mi sin\n14\n1\n2\n3\n4\n10\n11\n12\n13\n73\n2016\n2017\n2018\n2019\n2020\n') == 'sinyu\nimsul\ngyehae\ngapja\ngyeongo\nsinmi\nimsin\ngyeyu\ngyeyu\nbyeongsin\njeongyu\nmusul\ngihae\ngyeongja\n'
    assert solve('1 1\na\na\n1\n1\n') == 'aa\n'
    assert solve('10 12\nsin im gye gap eul byeong jeong mu gi gyeong\nyu sul hae ja chuk in myo jin sa o mi sin\n1\n2016\n') == 'byeongsin\n'
    assert solve('5 2\na b c d e\nhola mundo\n1\n5\n') == 'ehola\n'
    assert solve('4 4\na b c b\na b c b\n1\n3\n') == 'cc\n'
    assert solve('12 10\nyu sul hae ja chuk in myo jin sa o mi sin\nsin im gye gap eul byeong jeong mu gi gyeong\n14\n1\n2\n3\n4\n10\n11\n12\n13\n73\n2016\n2017\n2018\n2019\n2020\n') == 'yusin\nsulim\nhaegye\njagap\nogyeong\nmisin\nsinim\nyugye\nyugye\nsinbyeong\nyujeong\nsulmu\nhaegi\njagyeong\n'
    assert solve('2 6\na a\nb b c d e f\n1\n3\n') == 'ac\n'
    print('OK')

if __name__ == '__main__':
    main()
