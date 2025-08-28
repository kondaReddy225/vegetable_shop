veg = ['tomato','brinjal','carrot','drumstrick','beens','potato','beetroot']
quantity = [20,30,25,20,30,25,30]
#d_quantity = [20,30,25,20,30,25,30]
price = [20,50,30,20,50,60,55]
act_price = [15,45,27,16,40,50,50]
c_names = []
c_no = []
c_profit = []


items = []
i_profit = []

while True:
    print()
    person = input('who are you? \n 1. Owner  \n 2. Customer \n 3. Exit  \n Enter 1 or 2: ')
    
    if person == '1':
       user_id = input('Enter userId: ')
       password = input('Enter Password: ')
       if user_id == 'userid' and password == '12345678':
           
           print('*'*5,'Welcome to Owner Section','*'*5)
           while True:
                                #owner section
                
                print()
                            #getting response form the owner
                print('1. Add Vegtables')
                print('2. Remove Vegtables')
                print('3. Update the vegtables')
                print('4. View Inventory') #overal profit
                print('5. View Customer details')
                print('6. View report')
                print('7. Total revenue (itemized profit)')
                print('8. Exit')
                print()
                res = input('Select one option from the above: ')

                if res == '1':
                            #add vegetables
                    item = input('Enter a vegtable name: ')
                    print()
                    if item in veg :
                        print(item,' is already in shop')
                    else:
                        veg.append(item) # item is added to the veg
                        i_qty = float(input(f'How much of quantity of {item} you want to add: '))
                        quantity.append(i_qty)
                        #d_quantity.append(i_qty)
                        i_price = int(input(f'what is the price for the {item}: '))
                        price.append(i_price)
                        i_ap = int(input(f'What is the actual price of {item}: '))
                        act_price.append(i_ap)
                        
                        print()
                        print(f'{item} is added ')
                        
                        

                elif res == '2':
                    print()
                    for v,q in zip(veg,quantity):
                        print(f'{v}    -     {q:.2f}kg')

                    print()
                             #remove vegtables
                    item = input('Which vegtable you want to remove: ')
                    print()
                    if item in veg:
                        i_idx = veg.index(item)
                        veg.remove(item)
                        quantity.remove(quantity[i_idx])
                        #d_quantity.remove(d_quantity[i_idx])
                        price.remove(price[i_idx])
                        act_price.remove(act_price[i_idx])
                        print(item,' is remove from the shop')
                        print()
                    else:
                        print(f'{item} is not available in shop')
                        print()
                elif res == '3':
                            #Update the vegetables
                        item = input('which item do you want to update: ')
                        print()
                        if item in veg:
                                #Item found in list
                            i_idx = veg.index(item) # index of item in shop veg
                            u_qty = input(f'Do you want to update the quantity of {item} yes/no : ')
                            
                            
                            if u_qty == 'yes':
                                while True:                            
                                    update = input(' 1. increment \n 2. decrement \n Enter 1 or 2: ')
                                    if update == '1':
                                                    #increasing quantity
                                        i_qty = float(input(f'How much quantity of {item} you want to increase: '))
                                        print()
                                        quantity[i_idx] +=i_qty
                                        #d_quantity[i_idx] +=i_qty
                                        print(f'{item} is updated to {quantity[i_idx]:.2f}kg')
                                        print()
                                        break
                                            
                                            
                                    elif update == '2':
                                        i_qty = float(input(f'How much quantity of {item} you want to decrease : '))
                                        print()
                                        quantity[i_idx]-=i_qty
                                        #d_quantity[i_idx] -= i_qty
                                        print(f'{item} is updated to {quantity[i_idx]:.2f}kg')
                                        print()
                                        break
                                    elif update == '0':
                                        break
                                    else:
                                        print('Choose the correct option')

                                    
                                    
                                
                            u_price = input(f'Do you want to update the Price of {item} yes/no: ').strip().lower()

                            if u_price == 'yes':
                                #updating the selling price
                                 new_p = float(input(f'Enter new price for the {item}: '))
                                 price[i_idx] = new_p

                            u_ap = input(f'Do you want to update the Actual Price of {item} yes/no: ').strip().lower()
                            

                            if u_ap == 'yes':
                                #updating actual price
                                new_ap = float(input(f'Enter new price for the {item}: '))
                                act_price[i_idx] = new_ap
                            print()    
                            print(item,' is updated')
                            print()

                        else:
                             print(item,' is not availble in shop')
                             print()
                        
                   
                elif res == '4':
                                    #View Inventory
                        print()
                        #print(c_profit)
                        #s = 0
                        '''for p,n in zip(c_profit,c_names):
                            s+=p
                            print('profit from -', n ,' - ', p,'/-')
                        print()
                        print('total profit-',s)'''
                        for v,q,p,ap in zip(veg,quantity,price,act_price):
                            print(f'{v}   -   {q:.2f}kg     price: {p:.2f}/-     actual price: {ap:.2f}/-')
                        
                        
                       

                elif res == '5':
                        
                        #View Customer details
                        print('*'*5,'Customer Details','*'*5)
                        print()

                        for n,m,p in zip(c_names,c_no,c_profit):
                            print(f'Name:{n}         Mobile no: {m}         profit :{p:.2f}/-')
                            

                elif res == '6':
                                #View report
                        print('*'*5,'Report','*'*5)
                        print()
                        for v,q in zip(veg,quantity):
                            #print(v ,'      -      ', q,'kg')
                            print(f'{v}      -      {q:.2f}kg')
                        #print('profit')                            
                        s = 0
                        for p in c_profit:
                            s+=p

                        print()
                        print(f'total profit - {s:.2f}')

                        
                        '''s1 = 0
                        print('pff')
                        for p in c_profit:
                            s1+=p
                        print(s1)'''
                            

                                    

                elif res == '7':

                                    #Total revenue(itemized profit)
                    #print(items,i_profit)
                    print()
                    for i,p in zip(items,i_profit):
                        print(f'   {i}      -      {p:.2f}/-')
                       


                elif res == '8':
                            #Exit
                    print()
                    for v,q,p,a in zip(veg,quantity,price,act_price):
                            #print(v ,'  -   ',q,'kg','selling price',p,'/-','   actual price' ,a,'/-')
                            print(f'{v}    -    {q:.2f}kg   selling Price: {p}/-    actual Price: {a}/-')
                            
                    
                    break
                    
                else:
                    print('Choose correct option: ')
           

       else:
           print('Wrong Credentials! Please give correct password and userid')

                    

              
                    
                    


    elif person == '2':
        print('*'*5,'Welcome to customer Section','*'*5)
        print()
        c_veg = []
        c_price =[]
        c_quantity = []
        c_aprice = []
        #profit = 0
        profit = 0
        

        while True:
                 print()
                 print('1. Add Cart')
                 print('2. Remove Cart')
                 print('3. Modify Cart')
                 print('4. View Cart')
                 print('5. Billing')
                 print('6. Exit')
                 print()

                 res = input('Choose any one: ')
             
                 if res == '1':
                         
                         #add cart
                         print()
                         for v,q in zip(veg,quantity):
                            #print(v ,'      -      ', q,'kg')
                            print(f'{v}      -      {q:.2f}kg')
                         print()
                         while True:
                             print()
                             item = input(' Do you want to exit enter 0 \n Which vegtable you want to add to cart: ')
                             if item == '0':
                                 break
                             
                             if item in veg:
                                 if item in c_veg:
                                     print(item,' is already in your cart')
                                     
                                 else:
                                     idx = veg.index(item) #index value of item from the shop veg
                                     
                                     qty = float(input(f'How much quantity of {item} you want: '))
                                     print()
                                     if qty == 0 or qty<0:
                                         print('add more than 1gm')
                                         continue
                                     else:
                                         if qty <= quantity[idx]:
                                             c_veg.append(item)
                                             c_quantity.append(qty)
                                             ##quantity[idx] = quantity[idx]- qty
                                                #profit
                                             a_p = act_price[idx]
                                             
                                             '''t_ap = qty*a_p
                                             s_p = price[idx]
                                             t_sp = qty*s_p
                                             
                                             prf = t_sp-t_ap
                                             
                                             profit+=prf'''
                                             
                                             '''items.append(item)
                                             i_profit.append(prf)
                                             print(items)'''
                                                       
                                             c_price.append(price[idx])
                                             
                                             c_aprice.append(a_p)
                                             print(item,' is added to cart')
                                            
                                         else:
                                             if quantity[idx] != 0:
                                                 print(f'{quantity[idx]}kg of {item} only have in shop')
                                             #print(item,' is out of stock')
                                         

                                
                             else:
                                 print(item,'is not availble in shop')
                                 

                 elif res == '2':
                           # Remove cart
                          print()
                          item = input('Which vegtable you want to remove from the cart: ')
                          
                          if item in c_veg:
                              idx = c_veg.index(item) #cart index
                              s_idx = veg.index(item)  #shop index
                              

                                          #profit
                              
                              a_p = act_price[s_idx]
                              
                              '''t_ap = c_quantity[idx]*a_p
                              s_p = price[s_idx]
                              t_sp = c_quantity[idx]*s_p
                              
                              prf = t_sp-t_ap
                              profit-=prf'''
                              

                              c_veg.remove(item)

                              ##quantity[s_idx] = quantity[s_idx]+c_quantity[idx]
                              
                              c_quantity.remove(c_quantity[idx])
                              c_price.remove(c_price[idx])
                              
                              c_aprice.remove(a_p)
                              
                              
                              #i_profit.remove(idx)

                              
                              print(item,' is removed from the cart')
                              #print(c_veg,c_price,c_quantity)

                          else:
                              print(item,' is not availble in cart')

                 elif res == '3':
                              #modify cart
                          print()
                          item = input('Which vegtable you want to modify: ')
                          if item in c_veg:
                              idx = c_veg.index(item) #index of cart
                              s_idx = veg.index(item)  #shop veg index
                              
                              while True:
                                  opt = input(' 1. increase the quantity \n 2. decrease the quantity \n Choose 1 or 2 : ')
                                  if opt == '1':
                                      i_q = float(input('Enter how much quantity you want to add:  '))
                                      
                                      ##if i_q <= quantity[s_idx]:
                                      if c_quantity[idx]+i_q  <= quantity[s_idx]:
                                          
                                          c_quantity[idx] = c_quantity[idx]+i_q
                                          ##quantity[s_idx] = quantity[s_idx]-i_q

                                                  #profit
                                          '''a_p = act_price[s_idx]
                                          t_ap = c_quantity[idx]*a_p
                                          s_p = price[s_idx]
                                          t_sp = c_quantity[idx]*s_p
                                          
                                          prf = t_sp-t_ap'''

                                          #profit+= prf
                                          #profit= prf
                                          print(f'{item} is updated to {c_quantity[idx]} kg')
                                        
                                      else:
                                          print(item,'out of stock')
                                      break
                                      
                                  elif opt == '2':
                                      d_q = float(input('Enter how much quantity you want to remove: '))
                                      c_quantity[idx] = c_quantity[idx]-d_q
                                      #quantity[s_idx] = quantity[s_idx]+d_q

                                              #profit
                                      '''a_p = act_price[s_idx]
                                      t_ap = c_quantity[idx]*a_p
                                      s_p = price[s_idx]
                                      t_sp = c_quantity[idx]*s_p
                                      
                                      prf = t_sp-t_ap

                                      #profit-= prf
                                      profit= prf'''

                                      
                                      if c_quantity[idx] == 0:
                                          c_quantity.remove(c_quantity[idx])
                                          c_veg.remove(c_veg[idx])
                                          c_price.remove(c_price[idx])
                
                                  #print(c_veg,c_quantity,c_price)
                                      print(f'{item} is updated to {c_quantity[idx]} kg')
                                      break
                                  elif opt == '0':
                                      break
                                  else:
                                      print()
                                      print('Choose correct option')
                          else:
                              print()
                              print(item,' is not availble in your cart')

                 elif res == '4':
                             #View Cart
                             print('*'*5,'CART','*'*5)
                             print()
                             for v,q in zip(c_veg,c_quantity):
                                 print(v,'  -  ',q,'kg')

                 elif res == '5':
                             #Billing
                             print()
                             name = input('Enter your Name: ')
                             
                             
                             m_no = int(input('Enter your mobile number: '))
                             if len(str(m_no)) == 10:
                                 
                                 print('*'*5,'BILL','*'*5)
                                 print()
                                 total = 0
                                 
                                 for v,q,p in zip(c_veg,c_quantity,c_price):
                                     total+=q*p
                                     
                                     print(f'{v} - {q:.2f}kg  Price - {q*p:.2f}')
                                 #print('c_p',c_price,'c_v',c_veg,'c_ap',c_aprice,'c_q',c_quantity)
                                 for p,v,ap,q,oq in zip(c_price,c_veg,c_aprice,c_quantity,quantity):
                                        a_price = ap*q
                                        s_price = p*q
                                        prf = s_price-a_price
                                        profit+=prf

                                        
                                        ix= veg.index(v)
                                        quantity[ix]-=q
                                        
                                        if v in items:
                                            idx = items.index(v)
                                            i_profit[idx] = i_profit[idx]+prf
                                        else:
                                            items.append(v)
                                            i_profit.append(prf)

                                 #d_quantity=quantity

                                 if m_no in c_no:
                                     ix = c_no.index(m_no)
                                     #c_profit[ix] = c_profit[ix]+profit
                                     
                                     c_profit[ix]+=profit
                                 else:
                                     
                                     c_no.append(m_no)
                                     c_names.append(name)
                                 
                                     #c_profit.append(profit)
                                     
                                     c_profit.append(profit)
                                 print()
                                
                                            
                                 

                                 '''print('d_q',d_quantity)
                                 print('q',quantity)
                                 print('items',items)
                                 print('profit',i_profit)'''
                                         
                                 print(f'--------> Total amount is: {total:.2f}/- ')
                                 print()
                                 print(f'{name} Thanks for visiting veg market')
                                 break

                             else:
                                print('Mobile number must be 10 numbers')
                                
            
                 elif res == '6':
                     print()
                     print('visit Again')
                     c_veg.clear()
                     c_price.clear()
                     c_quantity.clear()
                     c_aprice.clear()
                     #profit = 0
                     profit = 0
                     break
                 else:
                     print('Please Choose correct option')
                     
             
    elif person == '3':
        print()
        #print('Choose correct one')
        
        close = input('Do you want to close the shop: ').strip().lower()
        if close == 'yes':
            break
    else:
        
        print('Choose correct one')

































    


