employee={"empid":12, "empname":"sanjay", "course":["c", "py", "AI"],

          "person":{"id":12, "name":"nandhini"}


          }

 

#employee.popitem()

print(employee.get("person"))


employee.get("person").pop("name")
print(employee)

