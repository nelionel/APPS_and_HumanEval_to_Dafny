method {:test} TestSolve1() {
    var result := solve("6\n10 7 1 9 10 15\n");
    expect result == "26\n";
}

method {:test} TestSolve2() {
    var result := solve("1\n400000\n");
    expect result == "400000\n";
}

method {:test} TestSolve3() {
    var result := solve("7\n8 9 26 11 12 29 14\n");
    expect result == "55\n";
}

method {:test} TestSolve4() {
    var result := solve("10\n10 60 12 13 14 15 16 66 18 130\n");
    expect result == "130\n";
}

method {:test} TestSolve5() {
    var result := solve("2\n399999 400000\n");
    expect result == "799999\n";
}

method {:test} TestSolve6() {
    var result := solve("2\n2 1\n");
    expect result == "2\n";
}

method {:test} TestSolve7() {
    var result := solve("7\n2 1 4 3 4 5 8\n");
    expect result == "14\n";
}

method {:test} TestSolve8() {
    var result := solve("2\n1 1\n");
    expect result == "1\n";
}

method {:test} TestSolve9() {
    var result := solve("9\n18 11 24 7 18 10 1 20 17\n");
    expect result == "24\n";
}

method {:test} TestSolve10() {
    var result := solve("9\n1 3 1 2 6 3 4 5 9\n");
    expect result == "12\n";
}

method {:test} TestSolve11() {
    var result := solve("9\n1 3 1 2 6 2 3 4 9\n");
    expect result == "10\n";
}

method {:test} TestSolve12() {
    var result := solve("3\n3 6 5\n");
    expect result == "8\n";
}

method {:test} TestSolve13() {
    var result := solve("8\n1 2 3 4 5 7 8 9\n");
    expect result == "24\n";
}

method {:test} TestSolve14() {
    var result := solve("8\n1 1 2 2 3 3 4 4\n");
    expect result == "7\n";
}

method {:test} TestSolve15() {
    var result := solve("9\n1 1 1 5 5 5 9 9 9\n");
    expect result == "15\n";
}

method {:test} TestSolve16() {
    var result := solve("9\n4 10 21 7 23 9 15 11 12\n");
    expect result == "44\n";
}

method {:test} TestSolve17() {
    var result := solve("8\n1 1 1 1 1 3 4 5\n");
    expect result == "13\n";
}

method {:test} TestSolve18() {
    var result := solve("6\n1 1 1 2 3 4\n");
    expect result == "10\n";
}

method {:test} TestSolve19() {
    var result := solve("8\n1 1 1 1 1 2 3 4\n");
    expect result == "10\n";
}

method {:test} TestSolve20() {
    var result := solve("10\n1 1 1 1 1 1 1 1 1 1\n");
    expect result == "1\n";
}