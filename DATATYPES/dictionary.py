dic1={"masala":"spicy","ginger":"zesty","garlic":"pungent"}
print(dic1)
print(dic1["masala"])
for chai in dic1:
 print(chai)

dic1.pop(chai)
print(dic1)
dic1["coriander"]="fragrant"
print(dic1)
del dic1["ginger"]
print(dic1.keys())

# generators in python
sqquared_num={
  x:x*x for x in range(11)
}






print(sqquared_num)
