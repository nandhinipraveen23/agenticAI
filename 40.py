employee={"empid":12, "empname":"sanjay", "course":["c", "py", "AI"]}


print(employee.get("course"))

tot_keys=employee.keys() # bring all the keys
print(tot_keys)

tot_val=employee.values() # bring all the values

print(tot_val)


employee.pop("empname") # remove the specific data

print(employee)


