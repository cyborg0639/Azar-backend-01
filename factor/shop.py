"""  'carpet_market'
#3 types of codes for a shop
#seller_name
#customer_name
#product
#cost
#amount
#discount
#delivery_cost

#total_price-->factor


"""

# customer_name=str
# product_name=str
# price_of_product=int
# amount=int
# discount=int
# delivery_cost=int
#cost can't be lower than zero
#discount cant be lower than zero 
# #total cost cant be lower than discount 
# # discount cant be bigger than cost 
# total_price=0
# customer_name=input('enter your identity:\n').strip().lower()
# product_name=input('enter your custome_product:\n').strip().lower()
# amount=int(input('enter your amount:\n'))
# payment=input('did you pay?(yes/no):\n').strip().lower()
# price_of_product=float(100)
# delivery_cost=float(8)
# discount=11/price_of_product
# total_order=amount*(price_of_product)
# total_discount=(amount*(price_of_product))*discount


# total_price=(amount*(price_of_product)-total_discount)+delivery_cost 

# if amount<=0:
#     print('amount cant be lower than zero :\n')


# elif total_price<=0:
#     print('total price cant be lower than zero :\n')

# else:

#     if payment!='yes':
#         print('please choose cash/currency/check:\n')      
#     print('wellcome to our market|we hope to see you soon:\n')    
#     print(f'name:{customer_name}')
#     print(f'you choosed:{product_name}')
#     print(f'total_order:{total_order}$\n for {amount} | {product_name}')
#     print(f'total_discount:{total_discount}$\nfor{amount} | {product_name} ')
#     print(f'total_price with delivery cost:{total_price }$')


print('--track program:--')
Name=input('enter your name:\n')
Product_Name=input('enter custom product:\n')
Price_of_product=369

while True: # amount of product 
    try:
        quantity=int(input('enter the amount of product:\n'))
        if quantity<=0:
            print('quantity must be bigger than zero:\n')
            

        else:
            print(f'you choose {quantity}--{Product_Name}\n')
            
            break
    except ValueError:
        print('invalid input:\n')


subtotal=quantity*Price_of_product
discount=subtotal*0.2
delivery_cost=11
final_amount=subtotal - discount + delivery_cost

while True: # paid service checking
    try:
        paid=input('javabe pardakht:(yes,no)\n')
        if paid!='yes' or 'no':
            print('please enter only yes or no:\n')
            break
        else:
            print('you paid successfully:\n')

    except ValueError:
        print('invalid input:\n')

print('--factor--\n')

print(f'Name:{Name}\n')
print(f'Custome_Product:{Product_Name}\n')
print(f'Price_of_Product:{Price_of_product}\n')
print(f'sutotal:{subtotal}\n')
print(f'discount:{discount}\n')
print(f'delivery_cost:{delivery_cost}\n')
print(f'final_amount:{final_amount}\n')


    
# print('--invoice program')

# Name=input('enter your name:\n').strip().lower()
# Product_Name=input('Eneter product name:\n').strip().lower()

# #price of product
# while True:
#     try:
#         price_of_product=int(input('Enter price_of_product:\n'))
#         if price_of_product<=0:
#             print('price must be bigger than zero:\n')
        
#         else:
#             break

#     except ValueError:
#         print('please enter a valid number:\n')

# while True:
#     try:
#         quantity=int(input('enter your amount:\n'))
#         if quantity<=0:
#             print('quantity must be greater than zero:\n')

#         else:
#             break


#     except ValueError:
#         print('Eneter valid input')

# subtotal=price_of_product*quantity

# while True:
#     try:
#         discount=int(input('enter discount:\n'))

#         if discount<0:
#             print('discount cant be lower than zero:\n')

#         elif discount>subtotal:
#             print('discount must be lower than subtotal:\n')

#         else:
#             break

#     except ValueError:
#         print('please enter valid input:\n')

# while True:
#     try:
#         delivery_cost=int(input('enter delivery cost:\n'))
#         if delivery_cost<0:
#             print('delivery cost must be bigger than zero:\n')

#         else:
#             break

#     except ValueError:
#         print('please enter valid input:\n')

# while True:
#     javab_pardakht=input('has the customer paid:(yes,no)\n').strip().lower()

#     if javab_pardakht!='yes' or javab_pardakht!='no':
#         print('please enter only yes or no:\n')

#     else:
#         print('you paid successfully:\n')
#         break

# final_amount= subtotal - discount + delivery_cost


# print("\n------ Factor ------")
# print(f"Moshtari: {Name}")
# print(f"Kala: {Product_Name}")
# print(f"Gheymat vahed: {Price_of_Products:,} toman")
# print(f"Tedad: {quantity}")
# print(f"Jam kala: {subtotal:,} toman")
# print(f"Takhfif: {discount:,} toman")
# print(f"Hazine ersal: {shippingcost:,} toman")
# print(f"Mablagh pardakhti: {final_amount}toman")
    

        































