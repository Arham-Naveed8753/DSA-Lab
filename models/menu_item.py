class menuItems:
    # constructor creates a menu item
    def __init__(self , item_id , name ,  category,  price , available = True  ):
        self.id = item_id 
        self.name = name
        self.category = category 
        self.price = price
        self.available = available

    # Converting object into dictionary because Json cannot directly store custom python objects

    def to_dict(self):
        return {
        'id' : self.id ,
        'name' : self.name ,
        'price' : self.price ,
        'category' : self.category ,
        'available' : self.available
        }



    @classmethod
    # This does the opposite it takes a dictionary and create an object
    def from_dict( cls , data):
        return cls(
        item_id = data['id'] ,
        price = data['price'] ,
        category = data['category'] ,
        name = data['name'] ,
        available = data['available'] ,
            )


    # Ofcourse this function displays the output

    def display(self):

        status = 'Available' if self.available else 'Unavailable'

        print(f' Item_id : {self.id}')
        print(f' Name : {self.name}')
        print(f' Category : {self.category}')
        print(f' price : Rs.{self.price}')
        print(f' status : {status}')



# till now in this file we have made a constructor of MenuItem which stores the detail of a single menu item for example burger = menuItems ( id = 22 , price = '22$' ) and because it returns an objet so in the next function we turn this object into a dictionary which is pyhton default data structure which is like a python objects basically then when we we did this to store the data in Json file because we cannot store direct objects then in the third function we again converted dictionary into objects to use it in our program then in the final function we just displayed the output