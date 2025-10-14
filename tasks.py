import argparse
import datetime
import json
import os

parser = argparse.ArgumentParser(prog="task-cli")
subparser = parser.add_subparsers(dest='cmd')
#test cmd
# parser_add = subparser.add_parser('test')

#list by status parser cmd
#add task cmd
parser_add = subparser.add_parser('add')
parser_add.add_argument('add_task',nargs=1)

#update task cmd
parser_update = subparser.add_parser('update')
parser_update.add_argument('task_update',nargs=2)

#delete task cmd
parser_delete = subparser.add_parser('delete')
parser_delete.add_argument('task_delete',nargs=1)

#mark-in-progress cmd
parser_mkInProgress = subparser.add_parser('mark-in-progress')
parser_mkInProgress.add_argument('task_mark_in_progress',nargs=1)

#mark-done cmd
parser_mkDone = subparser.add_parser('mark-done')
parser_mkDone.add_argument('task_mark_done',nargs=1)

# list all tasks cmd
list_parser = subparser.add_parser('list')
list_parser.add_argument('list_tasks',nargs='?',default='listAll')

# list done tasks cmd
# parser_ltDone = subparser.add_parser('list')
# parser_ltDone.add_argument('list_done_tasks',nargs=1)

args = parser.parse_args()
list_dict ={}

#test function
# def testfunc():
#     with open("tasks.json",'r') as file:
#         Idlist = json.load(file)
#         Idcluster = [i['tasks_id'] for i in Idlist]
#         if 2 in Idcluster:
#             print("two is there")
            


#id generator
def id_gen():
    if os.path.exists("genId.json"):
        with open("genId.json",'r') as Id:
            lastId = json.load(Id)
            gen_id = lastId['id_counter']
            gen_id +=1
            lastId['id_counter']= gen_id
        with open("genId.json",'w') as I:
            json.dump(lastId,I,indent=2)
    else:
        id_dict = {'id_counter': 0}
        gen_id = id_dict['id_counter']
        gen_id +=1
        id_dict['id_counter']= gen_id
        with open("genId.json",'w') as G:
            json.dump(id_dict,G,indent=2)

    return gen_id


#---add task---
def add_task():
    task_id = id_gen()
    task_desc = args.add_task[0]
    status = 'todo'
    ct = datetime.datetime.now()
    created_at = ct.strftime("%d/%m/%Y %H:%M:%S")
    updated_at = None


    tasks = {
        'tasks_id':task_id ,
        'task_description': task_desc,
        'status': status,
        'createdAt': created_at,
        'updatedAt': updated_at
    }

    print(f"Task added successfully (ID: {task_id})")

    if  os.path.exists("tasks.json"):
        with open("tasks.json",'r') as file:
             t_list =json.load(file)
             t_list.append(tasks)
        with open("tasks.json",'w') as t:
           json.dump(t_list,t,indent=4)
    else:
        task_list = []
        task_list.append(tasks)
        with open("tasks.json",'w') as f:
           json.dump(task_list,f,indent=4)
   
#update tasks
def update_task():
    input_Id = int(args.task_update[0])
    new_task = args.task_update[1]

    if os.path.exists("tasks.json"):
        with open("tasks.json",'r') as file:
            t_list = json.load(file)
            Idcluster = [i['tasks_id'] for i in t_list]

            if input_Id in Idcluster:
                for i in t_list:
                    if i.get('tasks_id') == input_Id:
                        i.update({"task_description":new_task})
                        ut = datetime.datetime.now()
                        i.update({"updatedAt":ut.strftime("%d/%m/%Y %H:%M:%S")})
            else:
                print("Id does not exist.")
                    
        with open("tasks.json",'w') as file:
            json.dump(t_list,file,indent=4)
    else:
        print("No tasks added yet")


#delete tasks
def delete_task():
    input_Id = int(args.task_delete[0])
    if os.path.exists("tasks.json"):
        with open ("tasks.json",'r') as file:
            t_list = json.load(file)
            Idcluster = [i['tasks_id'] for i in t_list]

            if input_Id in Idcluster:
                for i in t_list:
                    if i.get('tasks_id') == input_Id:
                        t_list.remove(i)
            else:
                print("Id does not exist.")

        with open("tasks.json",'w') as file:
            json.dump(t_list,file,indent=4)
    else:
        print("No tasks added yet.")

#mark tasks status as in-progress
def mark_in_progress():
    input_Id = int(args.task_mark_in_progress[0])

    if os.path.exists("tasks.json"):
        with open("tasks.json",'r') as file:
            t_list = json.load(file)
            Idcluster = [i['tasks_id'] for i in t_list]

            if input_Id in Idcluster:
                for i in t_list:
                    if i.get('tasks_id') == input_Id:
                        i.update({"status":'in-progress'})
            else:
                print("Id does not exist.")
                    
        with open("tasks.json",'w') as file:
            json.dump(t_list,file,indent=4)
    else:
        print("No tasks added yet")

# mark task status as done
def mark_done():
    input_Id = int(args.task_mark_done[0])

    if os.path.exists("tasks.json"):
        with open("tasks.json",'r') as file:
            t_list = json.load(file)
            Idcluster = [i['tasks_id'] for i in t_list]

            if input_Id in Idcluster:
                for i in t_list:
                    if i.get('tasks_id') == input_Id:
                        i.update({"status":'done'})
            else:
                print("Id does not exist.")
                    
        with open("tasks.json",'w') as file:
            json.dump(t_list,file,indent=4)
    else:
        print("No tasks added yet")

#List all tasks
def list_task():
    if os.path.exists("tasks.json"):
        with open("tasks.json",'r') as file:
            t_list = json.load(file)
            print("-----Task Tracker----")
            for i in t_list:
                Idtask = i.get('tasks_id')
                task = i.get('task_description')
                print(f"ID:{Idtask} Task:{task}")
    else:
        print("No tasks available")

#List done
def list_tasks():
    taskStatus = args.list_tasks

    if os.path.exists("tasks.json"):
        with open("tasks.json",'r') as file:
            t_list = json.load(file)

            if taskStatus == 'listAll':
                print("-----Task Tracker----")
                for i in t_list:
                    Idtask = i.get('tasks_id')
                    task = i.get('task_description')
                    print(f"ID:{Idtask} Task:{task}")

            elif taskStatus == 'done':
                print("-----Done tasks-----")
                for i in t_list:
                    if i.get('status') == 'done':
                        task = i.get('task_description')
                        print(f"Task: {task}")

            elif taskStatus == 'todo':
                print("----Tasks todo-----")
                for i in t_list:
                    if i.get('status') == 'todo':
                        task = i.get('task_description')
                        print(f"Task: {task}")

            elif taskStatus == 'in-progress':
                print("-----Tasks in-progress----")
                for i in t_list:
                    if i.get('status') == 'in-progress':
                        task = i.get('task_description')
                        print(f"Task: {task}")
            else:
                print(f"'{taskStatus}' is not a valid option.")

    else:
        print("No tasks available")
#List to-do
#List in-progress

if args.cmd == 'add':
    add_task()
elif args.cmd == 'update':
    update_task()
elif args.cmd == 'delete':
    delete_task()
elif args.cmd == 'mark-in-progress':
    mark_in_progress()
elif args.cmd == 'mark-done':
    mark_done()
elif args.cmd == 'list':
    list_tasks()
elif args.cmd == 'test':
    # testfunc()
    pass

