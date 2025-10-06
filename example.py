# var = 1, 2, 3
# i = 0
# while i < len(var):
#     print(var[i])
#     i += 1

# correct_pin = ("4321")
# attempts = 0
# max_attempts = 3
# while attempts < max_attempts:
#        pin = input("enter your 4-digit PIN:")
#        if pin ==  correct_pin:
#            print("access granted")
#            break         
#        else:
#            attempts += 1
#            print("Incorrect pin.Try again")
# if attempts == max_attempts:
#     print("Account locked")
# #  
# grocery_list = []
# print("enter grocery items one by one.")
# print("type 'done' when you are finished")
# while True:
#   item = input("enter an item")
#   if item == "done":
#     break
#   grocery_list.append(item)
#   print("your grocery list")
#   start = 1 
#   for item in grocery_list: 
#     print(f"{start}.{item}")
#     start += 1 

# text = "python"
# for ch in text:
#     print(ch,end=" ")

# #     # 4Q
# for i in range(1,11):
#     if i==7:
#        continue
#     print(i)
# #   
# name ="python"
# print(name[2:6])
#     name = "Anjali123"
# if name.isalpha():
#     print("valid name")
# else:
#     print("invalid name") 
 ##############################################################################

# invoice_no = "98765A"
# if invoice_no.isdigit():
#     print("validate")
# else:
#     print("error")
#########################################################################
# username = "user_101"
# if username.isalnum():
#     print("valid")
# else:
#     print("not valid")
#############################################################################
# comment=" "
# if comment.isspace() :
#     print("warning:comment is blank")
# else:
#     print("comment submitted successfully")  
#########################################################################
# full_name = "priya kapoor"
# mobile = "9876504321"
# house_number = "45A"
# if full_name.isalpha():
#     print("full name is valid")
# else:
#     print("full name is invalid")
# if mobile.isdigit():
#     print("mobile is valid")        
# else:
#     print("mobile is invalid")
# if house_number.isalnum():
#     print("house_number is valid")
# else:
#     print("house_number is invalid") 
##########################################################################
# email = "user.name@example.com"
# if email.find("@example.com") :
#     print("corporate email detected")
# else:
#     print("external email,check domain.")
###############################################################
# name = ord(45)
# result(name)
################################################################
# scores = ([24,18,21,19,27])
# print(max(scores))
# print(min(scores))
# scores.append(23)
# print(scores)
# print(sum(scores))
###############################################################
# participants = ["Anna","Brian","Anna","David","Brian","Ella"]
# print(participants)
# participants.remove("Anna")
# participants.remove("Brian")
# print(participants)
#######################################################  
# pythonorder = ["Tshirt",2,"Jeans",1,"Socks",4,"Hat",1,"Tshirt",3]
# print(len(pythonorder))
# if "Jacket" in pythonorder:
#     print("Yes")
# else:
#     print("no")
# if 5 in  pythonorder:
#     print("yes")
# else:
#     print("no")
#########################################3
# print(pythonorder[0])
# print(pythonorder[9])
# print(pythonorder[2:7])
########################################
# for i in pythonorder:
#     print(i)
#################################
# pythonorder.append("Belt")
# print(pythonorder)
# pythonorder.extend(["Scarf",2])
# print(pythonorder)
# pythonorder.insert(2,'Socks')
# print(pythonorder)
# pythonorder.remove("Tshirt")
# print(pythonorder)
############################################
# list = pythonorder.index("Hat")
# print(list)
# print(pythonorder.count("Socks"))
# Backup_order = pythonorder.copy()
# print(Backup_order)
# Backup_order = pythonorder.clear()
# print(pythonorder)

######################################################
# order_quantities = [1,4,3,2,5,6,7,8,9]
# print(order_quantities)
# print(max(order_quantities))
# print(min(order_quantities))
# print(sum(order_quantities))
# list = print(sorted(order_quantities))
# list =  order_quantities.sort()
# print(order_quantities)
# order_quantities.reverse()
# print(order_quantities)
##################################
# TUPLE
# pythonbookings = ("Hatchback","Sedan","Suv","Sedan","Suv","Suv","Sedan")
# print(len(pythonbookings))
# print(pythonbookings.count("Suv"))
# print(pythonbookings.index("Sedan"))
# tuple = (tuple(pythonbookings))
# print(pythonbookings[2:6])
# for car in pythonbookings:
    # print(car)
# car1,car2 = "Hatchback","Sedan"
# print(car1)
# print(car2)
# #########################################
# pythonscore_list = [87,92,76,81,95,68]
# scores = (tuple(pythonscore_list))
# print(scores)
# print(len(pythonscore_list))
# print(sum(pythonscore_list))
# print(max(pythonscore_list))
# print(min(pythonscore_list))
# # print(sorted(pythonscore_list))

# ##########################################
# pythonlabels_a = ("A101","B202",)
# labels_b = ("C303",)
# labels = (pythonlabels_a + labels_b)
# print(labels)
# print(labels_b*3)
# print("B202" in labels_b)
# print("D404" not in labels_b)
#############################################3
# a = []
# print(type(a))
# b = ()
# print(type(b))
# c = {}
# print(type(c))


# x=set()
# print(type(x))
# # we have to represent with index value is caled order 
# # set and dictionary are unorderde
# x=set()
# x.add(7)
# print(x)
# x.add(7)
# print(x)
# a = {1,2,3}
# b = {4,5,6}
# c = a.intersection(b)
# print(c)
# sym = a & b
# print(a - b)
# # my_dict = {'name':'ALICE','age':'30'}
# # print(my_dict.items())
# # print(my_dict.keys())
# # print(my_dict.values())
# #############################33
# loyality_customers = set()
# print(loyality_customers)
# loyality_customers.add(101)
# loyality_customers.add(102)
# loyality_customers.add(103)
# loyality_customers.add(104)
# print(loyality_customers)
# loyality_customers.update([105,106,107,108,109])
# print(loyality_customers)
# loyality_customers.remove(106)
# print(loyality_customers)
# loyality_customers.discard(200)
# print(loyality_customers)
# loyality_customers.add(101)
# print(loyality_customers)
# loyality_customers.add(102)
# loyality_customers.add(103)
# loyality_customers.add(104)
# print(loyality_customers)
# loyality_customers.update([105,106,107,108,109])
# print(loyality_customers)
# loyality_customers.remove(106)
# print(loyality_customers)
# loyality_customers.discard(200)#in discard the element not present in the list it will not show the error
# print(loyality_customers)
# popped_customer =  loyality_customers.pop()
# print(popped_customer)
# print(loyality_customers)
#4 . length and membership

# print(len(loyality_customers))
# print(105 in loyality_customers)
# print(200 not in loyality_customers)
############################################3
# 5.SET RELATIONSHIPS AND ADVANCED OPERATIONS
# loyality_customers = {102,103,104,105,107,108,109}
# weekend_visitors = {103,104,110,111}
# # print(loyality_customers.union(weekend_visitors))
# # print(loyality_customers.intersection(weekend_visitors))# to remove common elements and get remaining elements
# # print(loyality_customers.difference(weekend_visitors))
# # sym = loyality_customers - weekend_visitors
# # print(sym)
# # loyality_customers.intersection_update(weekend_visitors)
# # print(loyality_customers)
# loyality_customers.difference_update(weekend_visitors)
# print(loyality_customers)
###############################
#6Q#
# loyalty_customers = {102,103,104,105,107,108,109}
# small_campaign = {104,107}
# print(small_campaign.issubset(loyalty_customers))
# print(loyalty_customers.issuperset(small_campaign))
#################################################
# def process_list_and_control_flow(input_numbers):
#     if input_numbers == []:
#         print("no numbers provided for processing")
#         return
#     for num  in input_numbers :
#         if num < 0:
#             print("Negative value",'input_numbers')
#             return
#     for num in input_numbers:
#         if num > 0:
#             print("psitive value","input_numbers")
#             return
# process_list_and_control_flow([])
# process_list_and_control_flow([1,2,-2,-3])
# process_list_and_control_flow([2,3,4,5])                    
#####################################
#########################
# def check_eligibility():
#     age = input("please enter your age")
#     age = int(age)
#     if age >= 18:
#         print("you are eligible")
#     else :
#         print("you are not eligible") 
# check_eligibility()   
# def check_eligibility():
#     age = int(input("please enter your age:"))
#     # print("your age", age)
#     if age >= 18:
#         print("you are eligible")
#     else:
#         print("you are not eligible")
# check_eligibility()
######################################  
# def sum_positive_numbers(numbers_list):
#     total_sum = 0
#     for num in numbers_list:
#         if num > 0:
#             total_sum += num
#     return total_sum

# numbers_list = [1, -3, 4, -5, 5]
# result = sum_positive_numbers(numbers_list)
# print(result)    
# ##########################################       

# def validate_text(text_input):
#     cleaned_text = text_input.strip().lower()
#     if len(cleaned_text) < 5:
    
    
#        print("too short")
#        return("too short")
#     else:
#         return cleaned_text

# validate_text("hi")
# validate_text("hellow")
              
######################################    

# def validate_text(text_input):
#     cleaned_text = text_input.strip().lower()
#     if len(cleaned_text) < 5:
#             print("Too short")
#     else:
#             return cleaned_text

# validate_text("hi")
# validate_text("hellow")
#########################  
# def square(num):
#     return num * num
# result = square(5)    
# print("square of 5 is:",result) 
################################
# def find_max(variable):  
#     return max(variable)
# result = find_max((10,20))
# print("maximum value is:",result) 

###################################

# def student_report(grades, **kwargs):
#     if grades:
#         avg = sum(grades)/len(grades)
#         print(f"Average grade: {avg}")
#     if  kwargs:
#             print("Additional details:")
#             for key, value in kwargs.items():
#                 print(f"- {key}: {value}")
#     else:
#         print("no grades provided")

# student_report([85, 90, 78], name="Alice", class_="10th Grade")
# recursive function
# def test(x):
#   # Base case: stop recursion when x is 1
#   if x == 1:  stop condition
#     return 5
#   else:
#     a = x * test(x - 1)  recursive condition
#     return a

# res = test(5)
# print(res)
# STRING
# def datatype(input):
#   result = print(int(input))

#    print(float(input))
 
#   result = print(list(input))

# result = print(dict(input))
#   result = print(set(input))
#   result = print(tuple(input))
#   result = print(bool(input))










# 
#INT#
# def datatype(x):
    
#     return
# x = 10
# datatype((x))
# datatype((x)) 
# datatype((x))     
# datatype((x))  
# datatype((x))
# datatype((x))    
# datatype((x))      
# print(float(x),str(x),bool(x))
#FLOAT#
# def datatype1(y): 
#     return
# y = 10.5
# datatype1(int(y))    
# datatype1(bool(y))
# # datatype1dict(y)) elements have more than 1 required
# # datatype1(tuple(y))  float obj is not iterable
# datatype1(str(y))     
# # datatype1(set(y))        float obj is not iterable
# # datatype1(list(y))           float obj is not iterable
# print(int(y),bool(y),str(y))

#STR#
# def datatype2(z):
    
   
#     return{
#     datatype2(list(z))
   
#     }
# z = 5
# datatype2(type(z))
# print(datatype2)
   

# def datatype(a):
#     print(type(a))
#     print(str(a))
#     b = str(a)
#     print(type(b))
#     print((a))
#     print(bool(a))
#     print(list(a))
#     print(set(a))
# a = 5
# datatype(a)

# a = 5

# list_var = [a]
# set_var = {a}
# tuple_var = (a,)
# dict_var = {"value": a}

# print("List:", list_var)
# print("Set:", set_var)
# print("Tuple:", tuple_var)
# print("Dict:", dict_var)

# def datatype(key, value):
#     "float":float(a),
#     "set":set(a),
#     "list":list(a),
#     "tuple":tuple(a),
#     "dict":dict(a),
#     "str":str(a),
# a = 5
# datatype(a)


# def convert(x):
#   return{
#       "int": int(x),
#       "list": list(str(x)),
#       "tuple": tuple(str(x)),
#       "set": set(str(x)),
#       # "dict": dict(str(x)),
#       "float": float(x),
#       "str": str(x),
#       "bool": bool(x),
#   }
# x = 5
# result = convert(x)
# print(result)

# def outer(name):
#   print(name)
#   def inner(age):
#     print("name function",age)
#   inner("xyz")

# outer("charana")    


# class is an template we have to implement structures inside the class
# object is the real world object ,we have to give the input at instance and it is interconnection of input and class



# class Dog1:
#   specifies = "canis familiers"
# dog1:Dog1()
# dog2:Dog1()
# print(Dog1.specifies)
# print(Dog1.specifies)  
# class Dog1:
#   specifies = "canis familiers"
# Dog1()
# Dog1()
# print(Dog1.specifies)
# print(Dog1.specifies) 


# num = 15
# # num %= 5
# # print(num)
# num /= 2
# print(num)



# let x=[10,20,30,40,50,60]
# for(let i=0,i<3,i++)
#    {x.push(x.shift());}
# console.log(x);   




# x = [10,20,30,40,50]
#     print(min(x))

# def add(a,b):
#    print(a+b)
#    return
# add(3,4)
# add("hellow" , "world")
# if __name__ == "__main__":
#     Example usage:
#     strs = ["flower", "flow", "flight"]
#     print((strs[0,1]))
#     pass
function App() {
  return (
    <div className="App">
      <h1>Hello World!</h1>
    </div>
  );
}

export default App;

