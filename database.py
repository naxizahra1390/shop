import sqlite3
import os
import requests
import json

class AlreadyExistsError (Exception):
    """ Raise when is product/factor/item/customer repeated """
    pass

class NotFoundError (Exception):
    """ Raise when product/factor/item/customer is not found """
    pass

class UnprocessableContentError (Exception):
    """ Raise when data is sent wrongly """
    pass

class CRUD:
    def __init__(self, api_url = "http://127.0.0.1:8000"):
        self.api_url = api_url
        self.code = ""
      
    def create_tables(self):
        
            endpoints = ["user", "customers", "factors", "products", "factor_details"]
            for endpoint in endpoints:
                url = f"{self.api_url}/tables/{endpoint}"
                try : 
                    response = requests.get(url)
                    if response.status_code == 200 :
                        return {"msg" : "", "status" : True, "code" : 200}
                    else :
                        return {"msg" : response.text, "status" : False, "code" : response.status_code}
                        
                        # =================Write at End ========================
                    
                except requests.exceptions.RequestException as e:
                    return {"msg" : "Connection Error\n(No Api Connected)! ", "status" : False, }

                    
                    
                    
                  
       
 

    def new_product(self,pname,price):
      
        url = f"{self.api_url}/product/"

        product_data = {
            "pname" : pname,
            "price" : price
        }

        try:

            response = requests.post(url,json=product_data)

            if response.status_code == 200 :
                return True
            
            elif response.status_code == 406 :
                raise AlreadyExistsError 
        
            else:
                response.raise_for_status() 

        except  requests.exceptions.RequestException as e:

            raise ConnectionError(f"OMG there is a BIG BUG {e}")
        
        

    def read_all_products(self):
        url = f"{self.api_url}/product/"
        response = requests.get(url)
        try:
            if response.status_code == 200:

                data = response.json()
                products = [ (d["id"], d["pname"], d["price"]) for d in data]
                return products
#For here we want to show the raise_for_status so that the program doesnt crash. show the msg using error.ui 
            else : 
                response.raise_for_status()
        except requests.exceptions.HTTPError as e : 
            raise 



    # ======================9============================
    def add_new_costumer(self,name,phone,photo):
        url = f"{self.api_url}/costumer"

        customer_data = {
            "cname" : name,
            "phone" : phone,
            "photo" : photo

        }

       

        response = requests.post(url,json=customer_data)
        

        if response.status_code == 200 :
            data = response.json()
            last_cid = data.get("id")
            return {"cid" : last_cid,"status" : True}
        elif response.status_code == 422 : 
            return {"msg" : "Fields Empty", "status" : False }
           

        

    
    def add_new_factor(self,cid,date,total):
        url = f"{self.api_url}/factor"

        factor_data = {
            "cid" : cid,
            "total" : total,
            "date" : date

        }
        response = requests.post(url,json=factor_data)
        

        if response.status_code == 200 :
            data = response.json()
            last_fid = data.get("id")
            return last_fid
    
        
         
    def update_factor (self,factor_id,total):
        url = f"{self.api_url}/factor/{factor_id}/{total}"

        response = requests.put(url=url)
        if response.status_code == 200 :
            return response.json()
        if response.status_code == 404:
            return {"msg" : "Factor not Found"}

     


    def del_factor(self,factor_id):
        url = f"{self.api_url}/factor/{factor_id}"

        response = requests.delete(url=url)
        if response.status_code == 200 :
            return response.json()
        if response.status_code == 404:
            return {"msg" : "Factor not Found"}
        
      
        
    def  add_factor_details(self,data_list):
        url = f"{self.api_url}/factor_details/"
        # use error.ui
        if data_list == []:
            return {"msg" : "Nothing to save"}
        else:
            data_item= {
                "pid": data_list[0][1],
                "fid": data_list[0][0],
                "no": data_list[0][3],
                "price": data_list[0][2]
                }
            response = requests.post(url,json=data_item)
            

            if response == 200:
                return response.json()
        

            elif response.status_code == 422:
                
                raise UnprocessableContentError


    def del_factor_details(self,factor_id) :
        url = f"{self.api_url}/factor_details/{factor_id}"

        response = requests.delete(url=url)
        
        if response.status_code == 200 :
            return {'msg' : "Deleted successfully"}
        
        elif response.status_code == 404 : 
            return {"msg" : "Not found"}

        else :
            return {"msg" : response.text}

   
    
    
    def read_factor_details(self,factor_id): # Cleaner ; Safer ; Updated
        url = f"{self.api_url}/factor_details/{factor_id}"

        response = requests.get(url)

        if response.status_code == 200 :
            details = response.json()
            return details
        
    
        
    def read_factor(self,factor_id,cname):
        url = f"{self.api_url}/factor/{factor_id}/{cname}"

        response = requests.get(url)

        if response.status_code == 200:     
            data = response.json()
            print(f"data reports from open.py : {data} ")
            return data

        elif response.status_code == 404:
            print(f"Raw response content: {response.text}")
            return {"msg" : "Factor Not Found", "status" : False}

        elif response.status_code == 422:
            print("UnprocessableContentError")
            raise UnprocessableContentError

    


    def read_products_by_id_name(self,product_id,pname):
        url = f"{self.api_url}/product/{pname}/{product_id}"
        response = requests.get(url)
        
        if response.status_code == 200:
                
                data = response.json()
                details = [ (data["id"], data["pname"], data["price"])]
                return details
                
        elif response.status_code == 404:
            raise NotFoundError()

        elif response.status_code == 422:
            raise UnprocessableContentError
        
        else:
            response.raise_for_status()
    
    
# THIS ONE HERE : DO IT (FIX THE QUERY IN FASTAPI )
    def read_costumer_by_id_name(self,cid,cname):
        url = f"{self.api_url}/costumer/{cname}/{cid}"

        response = requests.get(url)

        if response.status_code == 200:     
            data = response.json()
            print(data)
            details = [ (data["id"], data["cname"], data["fid"], data["pid"])]
            return details

        elif response.status_code == 404:
            return {"msg" : "Customer Not Found"}

        elif response.status_code == 422:
            return {"msg" : "Wrong Data"}

       
        

    def read_username(self,uname):
        url = f"{self.api_url}/user/{uname}"

        response = requests.get(url)
        if response.status_code == 200 :
            return response.json()
        
    
    def read_username_pass(self,uname,password):
        url = f"{self.api_url}/user/{uname}/{password}"

        response = requests.get(url)
      
        print(f"from db : {response.json()}")
        if response.status_code == 200 :
            return {"result" : response.json(),"status" : True}

        else :
            return {"result" : response.json(),"status" : False}


    def add_user_data(self,password,uname):
        url = f"{self.api_url}/user"

        new_user = {
            "password" : password,
            "username" :uname
        }

        response = requests.post(url=url,json=new_user)

        if response.status_code == 200 :
            return {"msg" : "User created"}

        else :
            return {"msg" : response.text}
                 

   




if __name__ == "__main__":
    crud = CRUD()

    