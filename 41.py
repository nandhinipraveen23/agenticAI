employee={"empid":12, "empname":"sanjay", "course":["c", "py", "AI"]}


print(employee.get("course"))


employee.update({"empid":100}) # modify the data


employee.update({"age":23})# if the given key is exist it will modify the data if the key is not exist it will add the new data
print(employee)

employee.get("course")[0]="cPP"


print(employee)

