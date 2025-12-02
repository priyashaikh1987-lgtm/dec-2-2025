set1 = {1,2,3}
print(set1)
set2 = {"every",1,2.67,(1,2,3)}
print(set2)
set3 = {"every","every",1,2,3}
print(set3)
set4 = set([1,2,3,2])
print(set4)
set5 = set([0,1,2,3,4,5])
print("orignal set ",set5)
set5.pop()
print("after removing element form set is ",set5)
set5.add(6)
print("after adding element in the set ",set5)
