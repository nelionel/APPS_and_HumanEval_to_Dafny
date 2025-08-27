method {:test} Test1()
{
    var result := solve("5\n.#...\n####.\n.####\n...#.\n.....\n");
    expect result == "YES";
}

method {:test} Test2()
{
    var result := solve("4\n####\n####\n####\n####\n");
    expect result == "NO";
}

method {:test} Test3()
{
    var result := solve("6\n.#....\n####..\n.####.\n.#.##.\n######\n.#..#.\n");
    expect result == "YES";
}

method {:test} Test4()
{
    var result := solve("6\n.#..#.\n######\n.####.\n.####.\n######\n.#..#.\n");
    expect result == "NO";
}

method {:test} Test5()
{
    var result := solve("3\n...\n...\n...\n");
    expect result == "YES";
}

method {:test} Test6()
{
    var result := solve("5\n.....\n.#...\n####.\n.####\n...#.\n");
    expect result == "YES";
}

method {:test} Test7()
{
    var result := solve("5\n#....\n###..\n.###.\n..##.\n..##.\n");
    expect result == "NO";
}

method {:test} Test8()
{
    var result := solve("10\n....#...#.\n.#.###.###\n#####.#.#.\n.#######..\n.#.##.#.#.\n######.###\n.#..#.#.#.\n.#..#####.\n##########\n.#..#...#.\n");
    expect result == "YES";
}

method {:test} Test9()
{
    var result := solve("10\n.#...#..#.\n..#.#.####\n.#####.##.\n.#########\n#####..##.\n.####..###\n...##...#.\n.#.####...\n###.####..\n.#....#...\n");
    expect result == "NO";
}

method {:test} Test10()
{
    var result := solve("4\n....\n.#..\n....\n....\n");
    expect result == "NO";
}

method {:test} Test11()
{
    var result := solve("8\n.#...##.\n##.##.#.\n#....##.\n#.###.##\n...##..#\n#..#.##.\n#..#.#..\n#....###\n");
    expect result == "NO";
}

method {:test} Test12()
{
    var result := solve("15\n.#...##.##.....\n.###.#.#.##..#.\n##.#####......#\n#....###.#..#..\n#.##.#.###.###.\n.###....#.###.#\n##.....##..#...\n.#.########...#\n##..#..##..#.##\n#...#....##....\n.......#.......\n.#..#.#.####...\n.#..#...#..###.\n#..#.#..#......\n###.....##....#\n");
    expect result == "NO";
}

method {:test} Test13()
{
    var result := solve("7\n.......\n.......\n.......\n.......\n.....#.\n....###\n.....#.\n");
    expect result == "YES";
}

method {:test} Test14()
{
    var result := solve("3\n...\n...\n...\n");
    expect result == "YES";
}

method {:test} Test15()
{
    var result := solve("9\n.#.#....#\n#.#.....#\n.#..#..#.\n#.#....##\n...#...#.\n#..###.#.\n....#..##\n.#.###...\n....##..#\n");
    expect result == "NO";
}

method {:test} Test16()
{
    var result := solve("5\n#####\n.....\n.....\n.....\n.....\n");
    expect result == "NO";
}

method {:test} Test17()
{
    var result := solve("5\n#...#\n.....\n..#..\n.....\n#...#\n");
    expect result == "NO";
}

method {:test} Test18()
{
    var result := solve("3\n###\n##.\n...\n");
    expect result == "NO";
}

method {:test} Test19()
{
    var result := solve("4\n....\n..#.\n.###\n....\n");
    expect result == "NO";
}

method {:test} Test20()
{
    var result := solve("3\n.#.\n#.#\n.#.\n");
    expect result == "NO";
}