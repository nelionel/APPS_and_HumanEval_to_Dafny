import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\nabcdef\nabdfec\n') == '4\n3 5 4 5 \n'
    assert solve('4\nabcd\naccd\n') == '-1\n'
    assert solve('50\nnyqahbyyoxltryqdmvenemaqnbakglgqolxnaifnqtoclnnqia\nnyqahbyyoxltryqdmvenemaqnbakglgqolxnaifnqtoclnnqia\n') == '0\n\n'
    assert solve('50\nnyqahbyyoxltryqdmvenemaqnbakglgqolxnaifnqtoclnnqia\nnyqahbyyoxluryqdmvenemaqnbakglgqolxnaifnqtoclnnqia\n') == '-1\n'
    assert solve('50\nvpdgzvgvgbichiiqdhytvcooetcgeecyueoylqzbtzzgaqhalt\nvpdgzvgvgbichiiqdhytvcooetcgeecuyeoylqzbtzzgaqhalt\n') == '1\n32 \n'
    assert solve('50\nvjrvahvokiudpiocpvoqsqhukavyrckhcbctrbprqxizcofrfr\nvjrvahvokuidpoicpvoqsqhukavyrckhcbctrbprqxizcofrfr\n') == '2\n10 14 \n'
    assert solve('50\nnyqahbyyoxltryqdmvenemaqnbakglgqolxnaifnqtoclnnqia\nnyqahbyyoxlnryqdmvenemaqnbakglgqolxnaifnqtocltnqia\n') == '62\n19 18 17 16 15 14 13 12 13 14 15 16 17 18 19 24 23 22 21 20 21 22 23 24 35 34 33 32 31 30 29 28 27 26 25 26 27 28 29 30 31 32 33 34 35 39 38 37 36 37 38 39 45 44 43 42 41 40 41 43 44 45 \n'
    assert solve('1\nk\nk\n') == '0\n\n'
    assert solve('1\no\nk\n') == '-1\n'
    assert solve('50\nababababababababababababababababababababababababab\nbbabababababababababababababababababababababababaa\n') == '49\n1 3 2 5 4 7 6 9 8 11 10 13 12 15 14 17 16 19 18 21 20 23 22 25 24 27 26 29 28 31 30 33 32 35 34 37 36 39 38 41 40 43 42 45 44 47 46 49 48 \n'
    assert solve('50\nababababababababababababababababababababababababab\nbababababababababababababababababababababababababa\n') == '25\n1 3 5 7 9 11 13 15 17 19 21 23 25 27 29 31 33 35 37 39 41 43 45 47 49 \n'
    assert solve('50\nsorrywawawawawawawawawawawawawawawawawawawawawawax\nsorryawawawawawawawawawawawawawawawawawawawawawawx\n') == '22\n6 8 10 12 14 16 18 20 22 24 26 28 30 32 34 36 38 40 42 44 46 48 \n'
    assert solve('50\nokokokokokokokokokokokokokokokokokokokokokokokokok\nkokokokokokokokokokokokokokokokokokokokokokokokoko\n') == '25\n1 3 5 7 9 11 13 15 17 19 21 23 25 27 29 31 33 35 37 39 41 43 45 47 49 \n'
    assert solve('2\nab\nbb\n') == '-1\n'
    assert solve('50\nxjjesjesjesjesjesjesjesjesjesjesjesjesjesjesjesjes\njesjesjesjesjesjesjesjesjesjesjesjesjesjesjesjesxj\n') == '80\n1 3 2 4 3 4 6 5 7 6 7 9 8 10 9 10 12 11 13 12 13 15 14 16 15 16 18 17 19 18 19 21 20 22 21 22 24 23 25 24 25 27 26 28 27 28 30 29 31 30 31 33 32 34 33 34 36 35 37 36 37 39 38 40 39 40 42 41 43 42 43 45 44 46 45 46 48 47 49 48 \n'
    assert solve('29\ntruongminhtrideptraimainyasuo\nminhtruongtritraidepyasoumain\n') == '55\n6 5 4 3 2 1 7 6 5 4 3 2 6 5 4 3 9 8 7 6 5 4 9 16 15 14 17 16 15 18 17 16 19 18 17 24 23 22 21 22 26 25 24 23 28 27 26 25 24 28 27 26 25 28 27 \n'
    assert solve('50\naclojlojlojlojlojlojlojlojlojlojlojlojlojlojlojloj\nlojlojlojlojlojlojlojlojlojlojlojlojlojlojlojlojac\n') == '96\n2 1 3 2 4 3 5 4 6 5 7 6 8 7 9 8 10 9 11 10 12 11 13 12 14 13 15 14 16 15 17 16 18 17 19 18 20 19 21 20 22 21 23 22 24 23 25 24 26 25 27 26 28 27 29 28 30 29 31 30 32 31 33 32 34 33 35 34 36 35 37 36 38 37 39 38 40 39 41 40 42 41 43 42 44 43 45 44 46 45 47 46 48 47 49 48 \n'
    assert solve('50\nacuojuojuojuojuojuojuojuojuojuojuojuojuojuojuojuoj\nuojuojuojuojuojuojuojuojuojuojuojuojuojuojuojuojac\n') == '96\n2 1 3 2 4 3 5 4 6 5 7 6 8 7 9 8 10 9 11 10 12 11 13 12 14 13 15 14 16 15 17 16 18 17 19 18 20 19 21 20 22 21 23 22 24 23 25 24 26 25 27 26 28 27 29 28 30 29 31 30 32 31 33 32 34 33 35 34 36 35 37 36 38 37 39 38 40 39 41 40 42 41 43 42 44 43 45 44 46 45 47 46 48 47 49 48 \n'
    assert solve('50\nrororororororororororororororororororororororororo\nororororororororororororororororororororororororor\n') == '25\n1 3 5 7 9 11 13 15 17 19 21 23 25 27 29 31 33 35 37 39 41 43 45 47 49 \n'
    assert solve('50\nyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyx\nxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxyxy\n') == '25\n1 3 5 7 9 11 13 15 17 19 21 23 25 27 29 31 33 35 37 39 41 43 45 47 49 \n'
    print('OK')

if __name__ == '__main__':
    main()
