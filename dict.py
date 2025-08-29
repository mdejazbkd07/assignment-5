std={'john':96,'sam':56,'alice':85,'ejaz':90,'shivam':45}
name=input("enter the name : ")
for i in std:
    if name in std:
        print(f"{name}'s marks = {std[name]}")
        break
    else:
        print("Student not found")
        break