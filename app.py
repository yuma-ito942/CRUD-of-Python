from flask import Flask,render_template,request,redirect

app = Flask(__name__)


class Person:
    def __init__(self,id,name,email):
        self.id = id
        self.name = name
        self.email = email

    def __str__(self):
        return f"Name:{self.name} | email:{self.email}"

class PersonList:
    def __init__(self):
        self.list = []

    def create(self,id,name,email):
        record = Person(
           id,
           name,
           email
        )
        self.list.append(record)

    def delete(self,id):
        for item in self.list:
            if id == item.id:
                self.list.remove(item)
                return self.list
        # return self.list
        

    def update(self,id,updatePerson): 
        for item in self.list:
            if id == item.id: 
                item.name = updatePerson['name']
                item.email = updatePerson['email']
                print("Updated")
                # return

    def findPerson(self,id):
        if not self.list:
            return("List is empty")
        else:
            for item in self.list:
                if item.id == id:
                    return(item)

    def getList(self):
        return self.list



personList = PersonList()
personList.create(1,'A',"a@gmail.com")
personList.create(2,'B',"b@gmail.com")
personList.create(3,'C',"c@gmail.com")
personList.create(4,'D',"d@gmail.com")

# personList.update(1,{'name':'AA','email':'email@gmail.com'})

# personList.delete(1)

# personList.findPerson(1)

# personList.getList()
 
@app.route("/")

def dashboard():
    records = personList.getList() 
    return render_template(
        "index.html",
        records = records
    )


@app.route("/add",methods=["GET","POST"])
def add_record():
    # count = len(personList.list) + 1
    count = personList.list[-1].id + 1
    if request.method == 'POST':
        personList.create(count,request.form['name'],request.form['email'])
        return redirect("/") 
    return render_template('add.html')

@app.route("/edit/<int:record_id>",methods=["GET","POST"])
def edit_record(record_id):
    record = personList.findPerson(record_id) 
    if request.method == "POST": 
        newName = request.form['name']
        newEmail = request.form['email']
        personList.update(record.id,{"name":newName,"email":newEmail})
        return redirect("/")
    # print("Record_id",record)
    return render_template(
        "edit.html",
        record = record
    )
 

@app.route('/remove/<int:record_id>',methods=['DELETE'])
def remove_record(record_id): 
    records = personList.delete(record_id)  
    return render_template(
        "index.html",
        records = records
    )

if __name__ == "__main__" :
    app.run(debug=True)