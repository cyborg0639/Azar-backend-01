"""  'carpet_market'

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
#total cost cant be lower than discount 
# discount cant be bigger than cost 
total_price=0
customer_name=input('enter your identity:\n').strip().lower()
product_name=input('enter your custome_product:\n').strip().lower()
amount=int(input('enter your amount:\n'))
payment=input('did you pay?(yes/no):\n').strip().lower()
price_of_product=float(100)
delivery_cost=float(8)
discount=11/price_of_product
total_order=amount*(price_of_product)
total_discount=(amount*(price_of_product))*discount


total_price=(amount*(price_of_product)-total_discount)+delivery_cost 

if amount<=0:
    print('amount cant be lower than zero :\n')


elif total_price<=0:
    print('total price cant be lower than zero :\n')

else:

    if payment!='yes':
        print('please choose cash/currency/check:\n')      
    print('wellcome to our market|we hope to see you soon:\n')    
    print(f'name:{customer_name}')
    print(f'you choosed:{product_name}')
    print(f'total_order:{total_order}$\n for {amount} | {product_name}')
    print(f'total_discount:{total_discount}$\nfor{amount} | {product_name} ')
    print(f'total_price with delivery cost:{total_price }$')


    

    































