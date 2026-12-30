def task(): #ismai  sare task hoge enetred by the user
    tasks= [] #empty list , iss se humare task enter hioge , update hoge 
    print("---WELCOME TO THE TASK MANAGEMENT APP ---")

    #user se input lenge kitne task hum lena chahte hai 
    total_task = int(input("Enter ur number of tasks : "))
    #loop chlayenge jismai user apne task enter krega and voh task humare empty task list mai add ho jayenge
    for i in range(1, total_task+1):
        task_name = input(f"Enter task {i} = ") # enter task 1 = , aise show hoga
        tasks.append(task_name) # humara task add ho  jayaega tasks list mai 

    print(f" Today's tasks are\n{tasks}") # joh bhi humne input liye hai unko ek baar print krva do

    while True:
        operation = int(input("Enter 1-Add\n2-Update\n3-Delete\n4-View\n5-Exit/Stop")) 
        #above , joh bhi user perform krna chahe with the operation variable voh kr skta hai
        if operation ==1:
            add=input("Enter task u want to add = ")
            tasks.append(add)
            print(f"Task {add} variable has been successfully added...")
        
        elif operation ==2:
            updated_val = input("Enter task name u want to update = ")  # update krne ke liye user task name..
            # btayega jo bhi usko update krna hai 
            if updated_val in tasks :  # we check jo task update krne ke liye kha hai woh list mai hai ya nhi
                new_task=input("Enter new task = ") # agr list mai hai toh update krdo 
            # jis value ko update krna chahte hai uss value ka hme index pta hona chahiye , fir usi index ki
            # help se hum purana vala task aur jo user ki trf se new data aya hai unko exchange kr payaenge 
            # we will use indexing for this 
            ind=tasks.index(updated_val) # jo task user chahta hai ki it should be updated uska indx 
            # it will return integer value as it is index
            tasks[ind]= new_task #purane vale task ko humne new task (updated) task se exchange kr diya 
            print(f"Updated task {new_task}")

        elif operation ==3:
            del_val= input("Which task u want to delete = ")
            if del_val in tasks:
                ind=tasks.index(del_val) # task which we want to delete uska index pta krlo 
                del tasks[ind] # voh wale task ko hum delete kr denge 
                print(f"Task {del_val} has been deleted...")
            
        elif operation ==4:
            print (f" Total Tasks equal to = {tasks}")

        elif operation == 5:
            print ("Closing the Program...")
            break

        else :
            print("Invalid Input")



def add_task(tasks, task_name):
    new_id = max(
        [task["id"] for task in tasks],
        default=0
    ) + 1

    tasks.append({
        "id": new_id,
        "name": task_name,
        "completed": False
    })


def update_task(tasks, task_id, new_name):
    for task in tasks:
        if task["id"] == task_id:
            task["name"] = new_name
            return True

    return False


def delete_task(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return True

    return False

