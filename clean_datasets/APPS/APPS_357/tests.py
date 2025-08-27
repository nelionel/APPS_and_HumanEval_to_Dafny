import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('Alex_and_broken_contest\n') == 'NO'
    assert solve('NikitaAndString\n') == 'YES'
    assert solve('Danil_and_Olya\n') == 'NO'
    assert solve('Slava____and_the_game\n') == 'YES'
    assert solve('Olya_and_energy_drinks\n') == 'YES'
    assert solve('Danil_and_part_time_job\n') == 'YES'
    assert solve('Ann_and_books\n') == 'YES'
    assert solve('Olya\n') == 'YES'
    assert solve('Nikita\n') == 'YES'
    assert solve('Slava\n') == 'YES'
    assert solve('Vanya\n') == 'NO'
    assert solve('I_dont_know_what_to_write_here\n') == 'NO'
    assert solve('danil_and_work\n') == 'NO'
    assert solve('Ann\n') == 'YES'
    assert solve('Batman_Nananananananan_Batman\n') == 'NO'
    assert solve('Olya_Nikita_Ann_Slava_Danil\n') == 'NO'
    assert solve('its_me_Mario\n') == 'NO'
    assert solve('A\n') == 'NO'
    assert solve('Wake_up_Neo\n') == 'NO'
    assert solve('Hardest_problem_ever\n') == 'NO'
    print('OK')

if __name__ == '__main__':
    main()
