import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3\ntab\none\nbat\n') == '6\ntabbat\n'
    assert solve('4 2\noo\nox\nxo\nxx\n') == '6\noxxxxo\n'
    assert solve('3 5\nhello\ncodef\norces\n') == '0\n\n'
    assert solve('9 4\nabab\nbaba\nabcd\nbcde\ncdef\ndefg\nwxyz\nzyxw\nijji\n') == '20\nababwxyzijjizyxwbaba\n'
    assert solve('5 6\najwwja\nfibwwz\nbjwker\ndfjsep\nzwwbif\n') == '18\nfibwwzajwwjazwwbif\n'
    assert solve('7 3\nbob\nmqf\nsik\nkld\nfwe\nfnz\ndlk\n') == '9\nkldbobdlk\n'
    assert solve('6 3\nwji\niwn\nfdp\nnwi\nsdz\nwow\n') == '9\niwnwownwi\n'
    assert solve('1 48\nyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy\n') == '48\nyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy\n'
    assert solve('26 1\nz\ny\nx\nw\nv\nu\nt\ns\nr\nq\np\no\nn\nm\nl\nk\nj\ni\nh\ng\nf\ne\nd\nc\nb\na\n') == '1\na\n'
    assert solve('4 2\nzz\nvv\nzv\nvz\n') == '6\nzvvvvz\n'
    assert solve('8 3\nttt\nttq\ntqt\nqtq\nqqq\ntqq\nqqt\nqtt\n') == '15\nttqtqqqqqqqtqtt\n'
    assert solve('13 4\nhhhm\nmhmh\nmmhh\nhmhm\nmhhm\nhmmm\nhhhh\nmmmm\nhmmh\nhhmm\nmmhm\nhhmh\nmhmm\n') == '28\nmhmhmmhhmmhmhmmhmhmmhhmmhmhm\n'
    assert solve('15 4\njjhj\nhjhh\njjjh\njjjj\nhjhj\nhjjj\nhhhh\nhhjh\njhjh\nhhhj\njhhh\njhjj\nhjjh\njjhh\nhhjj\n') == '52\njjhjhjhhjjjhhjhjhhhjjjhhhjjhhhjjjhhhjhjhhjjjhhjhjhjj\n'
    assert solve('19 6\nbbsssb\nbbsbsb\nbbssbb\nbssbbs\nsbbbsb\nsbbssb\nsbsbss\nssbsbb\nbssssb\nsssbsb\nbbbbbs\nsssbss\nbsssbb\nbssbbb\nsssssb\nbbbsbs\nsbbbbb\nbbbsss\nssbbbs\n') == '42\nbbsssbbssbbsbbbbbsbssssbsbbbbbsbbssbbsssbb\n'
    assert solve('19 5\nassaa\nsaaas\naaass\nassss\nsssas\nasasa\nsasss\naasaa\nsasaa\nsasas\nassas\nsssss\nasass\naaasa\nasaaa\nssaaa\naaaas\naasas\naassa\n') == '55\nassaaaaasssssassasaaaaasasssssasaaaaasassasssssaaaaassa\n'
    assert solve('20 8\ngggxgggg\nxxxggxxg\nxxgggxgx\nxxggxgxg\ngxxxxxxg\ngxggxxxg\nxxgxxxgx\ngggxgggx\nxgxxggxx\ngxgggxgg\nggxxggxg\nxxggxxxg\nxgggxgxg\nxgggxxxx\nxxggxggg\ngxgxxxgx\nggxgxxxx\nggggxxgg\nggggxxgx\nxxgxxgxx\n') == '8\nxxgxxgxx\n'
    assert solve('16 9\nviiviiviv\nivviivivv\nivvivviiv\nivvvvvivv\nviviiivvv\nivivivvii\niiiiiivvi\niiviviivv\niiiiviviv\niviviiiii\nvivviviiv\nviivivivi\niivvvvivv\niivviivvv\niiviiviiv\nivviiiiiv\n') == '0\n\n'
    assert solve('15 10\nhhhlhhllhh\nlllhlhllhl\nllhhllllhh\nlhhhhllllh\nlhhhllhlll\nllhhlhhhlh\nllhhhhhlhh\nhlllhhhhll\nhhlhhhhlll\nlhhllhhlll\nlhlhhllhhh\nhhlllhhhhl\nllllllhllh\nlhhhlhllll\nhlhllhlhll\n') == '0\n\n'
    assert solve('19 11\niijijiiiiii\njjjjjjjjiji\njjijjiiijij\nijjjjiiijij\njijijiijijj\niijiijiijij\niiijjijijjj\njjjjjjiiiij\niiiiijjiiii\njiijiijjjjj\niiiiijiijji\niijijjjijji\njijjjiijijj\nijjijiiijjj\nijijjjijjij\nijjjiiijjjj\nijjijiiijji\niijjjijiiii\niijijjijjjj\n') == '0\n\n'
    assert solve('9 2\nss\nat\nst\ntt\nta\nsa\nas\nts\naa\n') == '14\natstsaaaaststa\n'
    print('OK')

if __name__ == '__main__':
    main()
