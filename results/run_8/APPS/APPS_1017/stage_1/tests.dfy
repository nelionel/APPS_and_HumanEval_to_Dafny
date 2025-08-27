method {:test} TestSolve1() {
  var result := solve("1\n");
  expect result == "1\n";
}

method {:test} TestSolve2() {
  var result := solve("2\n");
  expect result == "1\n";
}

method {:test} TestSolve3() {
  var result := solve("3\n");
  expect result == "2\n";
}

method {:test} TestSolve4() {
  var result := solve("4\n");
  expect result == "3\n";
}

method {:test} TestSolve100() {
  var result := solve("100\n");
  expect result == "67\n";
}

method {:test} TestSolve101() {
  var result := solve("101\n");
  expect result == "67\n";
}

method {:test} TestSolve102() {
  var result := solve("102\n");
  expect result == "68\n";
}

method {:test} TestSolve1000000000() {
  var result := solve("1000000000\n");
  expect result == "666666667\n";
}

method {:test} TestSolve5() {
  var result := solve("5\n");
  expect result == "3\n";
}

method {:test} TestSolve6() {
  var result := solve("6\n");
  expect result == "4\n";
}

method {:test} TestSolve999999999() {
  var result := solve("999999999\n");
  expect result == "666666666\n";
}

method {:test} TestSolve999999998() {
  var result := solve("999999998\n");
  expect result == "666666665\n";
}

method {:test} TestSolve999999997() {
  var result := solve("999999997\n");
  expect result == "666666665\n";
}

method {:test} TestSolve999999996() {
  var result := solve("999999996\n");
  expect result == "666666664\n";
}

method {:test} TestSolve999999995() {
  var result := solve("999999995\n");
  expect result == "666666663\n";
}

method {:test} TestSolve999999994() {
  var result := solve("999999994\n");
  expect result == "666666663\n";
}

method {:test} TestSolve999999993() {
  var result := solve("999999993\n");
  expect result == "666666662\n";
}

method {:test} TestSolve999999992() {
  var result := solve("999999992\n");
  expect result == "666666661\n";
}

method {:test} TestSolve999999991() {
  var result := solve("999999991\n");
  expect result == "666666661\n";
}

method {:test} TestSolve1000() {
  var result := solve("1000\n");
  expect result == "667\n";
}