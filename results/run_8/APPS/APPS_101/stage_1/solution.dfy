method solve(x1: int, d1: int, x2: int, d2: int) returns (result: int) {
  var tmpCall1 := else (-x1 + d1 - 1);
  var tmpCall1 := if x1 >= 0 then 0 tmpCall1;
  var tmpCall2 := else (-x2 + d2 - 1);
  var tmpCall2 := if x2 >= 0 then x2 tmpCall2;
  result := tmpCall1 + tmpCall2;
}