

METADATA = {}


def check(candidate):
    assert candidate(2) == 4
    assert candidate(3) == 9
    assert candidate(4) == 16
    assert candidate(8) == 64
    assert candidate(10) == 100


from solution import car_race_collision as __candidate

def main():
    check(__candidate)
    print('OK')

if __name__ == '__main__':
    main()
