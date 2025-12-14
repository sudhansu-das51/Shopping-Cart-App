#define product class

class Product:

    def __init__(self, name, price):
         
         self.name = name

         self.price = price

#define Shoppingcart class         

class ShoppingCart:
     
     def __init__(self):
          
          self.items = []

    # Add product to cart   
     def add_item(self, product):
           
           self.items.append(product)

    # Remove product from cart by name

     def remove_item(self, name):
          
          self.items = [item for item in self.items if item.name != name]
           

    # display all items in cart

     def view_cart(self):
            
            if not self.items:
                 
                 print("Cart is empty.")

            else:
                  for i, item in enumerate(self.items, 1):
                           
                           print(f"{i}. {item.name} - ${item.price}")

    # calculate total price

     def total(self):
           
           return sum(item.price for item in self.items)
     

    # MAin app loop

def main():

           cart = ShoppingCart()

           products = [
                 Product("Shoes", 50),

                 Product("T-shirt", 20),

                 Product("Watch", 100),

                 Product("Cap", 10),
           ] 

           while True:
                 
                 print("\n***** Shopping Menu *****")

                 print("1. View Products")

                 print("2. Add to Cart")

                 print("3. Remove from Cart")

                 print("4. View Cart")

                 print("5. Checkout")

                 print("6. Exit")

                 choice = input("Select option:")

                 if choice == "1":
                       
                       for i, p in enumerate(products, 1):
                             
                             print(f"{i}. {p.name} - ${p.price}")

                 elif choice == "2":

                       p_id = int(input("Enter product number: ")) - 1

                       if 0 <= p_id < len(products):

                             cart.add_item(products[p_id])   

                             print("Added to cart.")

                       else:

                             print("Invalid Product.")  


                 elif choice == "3":

                       name = input("Enter product name to remove:")     

                       cart.remove_item(name)

                       print("Removed from cart.")   

                 elif choice == "4": 

                       cart.view_cart()

                 elif choice == "5":
                       
                       cart.view_cart()

                       print("Total: $", cart.total())

                 elif choice == "6":

                       print("Thanks for shopping!")    

                       break

                 else: 
                       
                       print("Invalid Choice.")

main()    




