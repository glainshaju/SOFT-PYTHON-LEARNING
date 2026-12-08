#1
product = ("P202","Umbrella","Utility",200,3)
print(product)
print(type(product))
#2
product_id , product_name ,section ,price ,quantity = product
print(product_id)
print(product_name)
print(section)
print(price)
print(quantity)
print(product[1])
print(product[3:])
#3
amount = price * quantity
print("amount =",amount)
if quantity >= 5:
    print("Wholesale Order")
else:
    print("Retail Order")
#4
amount_list= [300,600,600,600,200,1400]
print("amount List :",amount_list)
total_bill = sum(amount_list)
print("sum =",amount_list)
print("Costliest Amount :",max(amount_list))
print("Cheapest Amount :",min(amount_list))
print("Count of 600 :",amount_list.count(600))
amount_list.append(500)
print("Updated Amount List :",amount_list)
print("Length of Amount :",len(amount_list))
amount_list.sort()
print("Sorted List :",amount_list)
#5
if total_bill >= 5000:
    discount = total_bill * 10/100
elif total_bill >=3000:
    discount = total_bill * 5/100
else:
    discount = 0
final_bill = total_bill - discount
print("Total Bill =",total_bill)
print("Discount =",discount)
print("Final Bill =",final_bill)
#6
section_list = ["Stationery","Utility","Grocery","Utility","Stationery","Grocery"]
section_set = set(section_list)
print(section_set)
print("Unique Sections =",len(section_set))
print("Product section :",section in section_set)
#7
Front_shelf ={"Notebook","Marker","Water bottle"}
Back_shelf = {"Biscuits","Water bottle","Umbrella"}
print("Both Shelves :",Front_shelf & Back_shelf)
print("either shelf :",Front_shelf | Back_shelf)
print("Front shelf :",Front_shelf - Back_shelf)
Front_orginal = Front_shelf.copy()
#8
Front_shelf.add("Umbrella")
print(Front_shelf)
Front_shelf.remove("Marker")
print(Front_shelf)
#9
print("---- Product Bill -----")
print("Product ID :",product_id)
print("Product Name :",product_name)
print("Price :",price)
print("Quantity :",quantity)
print("Amount :",amount)
print("Total Bill :",total_bill)
print("Dicount Added :",discount)
print("Final Bill :",final_bill)
if product_name in Front_orginal:
    print("On front Shelf :Yes")
else:
    print("On Front Shelf :No")