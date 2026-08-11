#######🚀 MISSION CONTROL################

import random
import ast

missions=[]

def create_mission():
    mission_id=random.randint(1000,9999)
    
    
    while True:
        ##for title
        title=input("Enter your task name:   ")
        if title.strip():
            break
        else:
            print("Invalid title. Title cannot be empty.")
    ##for category
    
    while True:
        category=input("Enter your category choice:  ")
        if category.strip():
            break
        else:
            print("Invalid Category.it cannot be empty.")
            
    ####Priority
    
    while True:
        priority=input("Enter your priority level? (Normal/urgent/very urgent):  ").lower()
        if priority =="normal" or priority =="urgent" or priority =="very urgent":
            break
        else:
            print("Enter valid priority!")
            
    ######Estimated Effort
    
    while True:
        effort=input("Enter estimated efforts (15/30/45/60):  ")
        if effort=="15" or effort=="30" or effort=="45" or effort=="60":
            break
        else:
            print("enter vaid estimated effort time!")
    
    mission={
         "id": mission_id,
        "title":title,
        "category":category,
        "priority":priority,
        "effort":effort,
        "completed": False,
        "status":"active"

    
       
    }

    missions.append(mission)
    print("Mission created successfully!")
    

##########NEXT FEATURE############################
####################################VIEW MISSION###########################

def view_missions():
    if not missions:
        print("\n========== 📋 ALL MISSIONS ==========")

    else:
        print("MISSIONS")
    for index, mission in enumerate(missions, start=1):
            print(f"\n🚀 Mission {index}")
            print("-------------------------")
            print("🆔 ID:", mission["id"])
            print("📝 Title:", mission["title"])
            print("📂 Category:", mission["category"])
            print("⚡ Priority:", mission["priority"])
            print("⏱️ Effort:", mission["effort"], "minutes")
            print("📌 Status:", mission["status"])
            print("✅ Completed:", mission["completed"])
    print("\n====================================")
    

def operations():
    if not missions:
        print("mission not found")
    else:
        mission_id=int(input("enter your mission ID"))
    for mission in missions:
        if mission["id"]==mission_id:
            print("mission ID found.")
            action=input("Choose action (C/E/D/P): ").lower()
            if action=="c":
                mission["completed"]=True
                print("Mission Completed")
            elif action=="e":
                edit_choice = input("What do you want to edit? (T/C/P/E): ").lower()
                if edit_choice=="t":
                    new_title=input("emter new title")
                    mission["title"]=new_title
                    print("new title updated.")
                elif edit_choice=="c":
                    new_category=input("emter new category")
                    mission["category"]=new_category
                    print("new category updated.")
                elif edit_choice=="p":
                    new_priority=input("enter rew priority (Normal/Urgent/Very Urgent): ").lower()
                    if new_priority=="normal" or new_priority=="urgent" or new_priority=="very urgent":
                        mission["priority"] = new_priority
                        print("Priority updated successfully!")
                    else:
                        print("Invalid priority!")
                elif edit_choice=="e":
                    new_effort=input("Enter new effort (15/30/45/60): ")
                    if new_effort=="15" or new_effort=="30" or new_effort=="45" or new_effort=="60":
                        mission["effort"]=new_effort
                        print("effort updated")
                    else:
                        print("Invalid effort!")
                else:
                    print("invalid choice")
            elif action=="d":
                missions.remove(mission)
                print("Mission deleted successfully!")
            elif action=="p":
                mission["status"]="postponed"
                print("mission is postponed")
            else:
                print("action not found!")

def find_mission():
    
    if not missions:
        print("mission not found")
    else:
        keyword=input("Enter keyword to search: ").lower()
        found=False
        
    for mission in missions:
        if (keyword in mission["title"].lower()
        or keyword in mission["category"].lower()
        or keyword in mission["priority"].lower()):
            print("id:",mission["id"])
            print("Title:", mission["title"])
            print("Category:", mission["category"])
            print("Priority:", mission["priority"])
            found=True
    if not found:
        print("No matching missions found.")
def triage():
    if not missions:
        print("mission not found.")
    else:
        best_mission=None
    priority_value={
        "normal":1,
        "urgent":2,
        "very urgent":3
    }
    for mission in missions:
        if not mission["completed"]:
           current_priority = priority_value[mission["priority"]]

           if best_mission is None or current_priority > priority_value[best_mission["priority"]]:
                best_mission = mission
    if best_mission:
        print("Suggested Focus:", best_mission["title"])
    else:
        print("No pending missions.")
                
def save_mission():
    with open("mission.txt","w") as file:
        for mission in missions:
            file.write(str(mission)+ "\n")
   
def load_mission():
    try:
        with open("mission.txt","r") as file:
                for line in file:
                    mission=ast.literal_eval(line.strip())
                    missions.append(mission)
    except FileNotFoundError:
        print("No saved missions found.")
    ########MAIN FUNCTION###############
def main():
    load_mission()
    
    while True:
        print("\n╔══════════════════════════════╗")
        print("       🚀 MISSION CONTROL")
        print("╚══════════════════════════════╝")
        
        
        print("🆕 [N] New Mission")
        print("👀 [V] View Missions")
        print("⚙️  [O] Operations")
        print("🔎 [F] Find")
        print("🚦 [T] Triage")
        print("🚪 [X] Exit")
        
        command = input("\n💻 Command: ").lower() 
        print(repr(command))
               
        if command=="n":
            create_mission()
            
        elif command=="o":
            operations()
        
        elif command=="f":
            find_mission()
        elif command== "v":
            view_missions()
        
        elif command=="t":
            triage()
        
        elif command=="x":
            save_mission()
            print("\n💾 Saving missions...")
            print("✅ Save complete.")
            print("👋 Mission Control shutting down.")
            break
        
        else:
             print("❌ Invalid command!")
             
main()
    
            

       
       
    
    

        
    
            
            
            
            
            
        
    
        
            
                
            
            
            
        

        
          


            
    
    
            
    
            
    
        

    
    






