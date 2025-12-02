import array as arr
array1 = arr.array("i",[1,3,4,5,2,6,3,3,3,3,3,3,3,3])
print("orginal array is "+str(array1))
print("number of ocrence of 3 is "+str(array1.count(3)))
array1.reverse()
print("reverse the order of the items "+str(array1))