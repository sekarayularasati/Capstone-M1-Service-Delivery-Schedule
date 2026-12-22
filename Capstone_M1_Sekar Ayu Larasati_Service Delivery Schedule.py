# CAPSTONE PROJECT MODULE 1
# TOPIC: SERVICE DELIVERY SCHEDULE
#-------------------------------------------------------


# Dictionary Data Jadwal Service Delivery

schedule_data = {
    "IDS001": {
        "customer_name": "Yummy Restaurant",
        "pest_category": "Cockroach",
        "treatment_method": "Gel Baiting",
        "due_date": "2026-12-20",
        "technician": "Adam",
        "status": "Planned"
    },
    "IDS002": {
      "customer_name": "Logistic Tower",
      "pest_category": "Rodent",
      "treatment_method": "Trapping",
      "due_date": "2026-12-18",
      "technician": "Gandalf",
      "status": "Completed"  
    },
    "IDS003" : {
      "customer_name": "Nina Residence",
      "pest_category": "Termite",
      "treatment_method": "Termite Baiting",
      "due_date": "2026-12-21",
      "technician": "Adam",
      "status": "Planned"  
    },
    "IDS004": {
      "customer_name": "Roastery Cafe",
      "pest_category": "Mosquito",
      "treatment_method": "Fogging",
      "due_date": "2026-12-19",
      "technician": "Leo",
      "status": "Process"  
    },
   "IDS005": {
      "customer_name": "California Hotel",
      "pest_category": "Rodent",
      "treatment_method": "Baiting Station",
      "due_date": "2026-12-17",
      "technician": "Klip",
      "status": "Cancel"  
    }
}

# MAIN MENU
def display_main_menu():
    print('''
=== SERVICE DELIVERY SCHEDULE (PEST CONTROL) ===
1. Show/Search Schedules (Read)
2. Add New Schedule (Create)
3. Update Schedule (Update)
4. Delete Schedule (Delete)
5. Exit Program
''')

def main_menu():
    while True:
        display_main_menu()
        choice = input("\nEnter menu choice (1-5): ").strip()

        if choice == "1":
            menu_read()
        elif choice == "2":
            menu_create()
        elif choice == "3":
            menu_update()
        elif choice == "4":
            menu_delete()
        elif choice == "5":
            print("\nThank you for using Service Delivery Schedule System. Goodbye!\n")
            break
        else:
            print("⚠ Invalid choice. Please enter a number from 1-5.")

# Menampilkan Table Data
#----------------------------------------------------------------------

def show_table(data_dict):
    print("\n" + "=" * 103)
    print(f"{'ID':<8} | {'Customer Name':<17} | {'Pest Category':<14} | {'Method':<15} | {'Due Date':<12} | {'Technician':<10} | {'Status':<10}")
    print("-" * 103)
    for schedule_id, data in data_dict.items():
        print(
            f"{schedule_id:<8} | "
            f"{data['customer_name']:<17} | "
            f"{data['pest_category']:<14} | "
            f"{data['treatment_method']:<15} | "
            f"{data['due_date']:<12} | "
            f"{data['technician']:<10} | "
            f"{data['status']:<10}"
        )
    print("=" * 103 + "\n")

# 1. READ MENU
#-----------------------------------------------------------------------
def menu_read():
    while True:
        print("""
--- READ MENU (SERVICE DELIVERY SCHEDULE) ---
1. Show All Schedules
2. Search Schedule by ID
3. Filter Schedule by Status
4. Summary by Status
5. Back to Main Menu
""")

        choice = input("Choose menu (1-5): ").strip()

        if choice == "1":
            if len(schedule_data) == 0:
                print("⚠ Data doesn't exist.")
            else:
                show_table(schedule_data)
        
        elif choice == "2":
            if len(schedule_data) == 0:
                print("⚠ Data doesn't exist.")
            else:
                find_id = input("Enter Schedule ID (example : IDS001): ").strip().upper()
                if find_id in schedule_data:
                    show_table({find_id: schedule_data[find_id]})
                else:
                    print(f"⚠ Schedule with ID '{find_id}' not found.")      

        elif choice == "3":
            if len(schedule_data) == 0:
                print("⚠ Data doesn't exist.")
            else:
                status_filter = input("Enter status (Planned/Process/Completed/Cancel): ").strip().capitalize()
                filtered = {}
                for sid, data in schedule_data.items():
                    if data["status"] == status_filter:
                        filtered[sid] = data

                if len(filtered) == 0:
                    print(f"⚠ No schedule found with status '{status_filter}'.")
                else:
                    show_table(filtered)

        elif choice == "4":
            if len (schedule_data) == 0:
                print("⚠ Data doesn't exist.")
            else:
                count_status = {}
                for data in schedule_data.values():
                    st = data["status"]
                    if st in count_status:
                        count_status[st] += 1
                    else:
                        count_status[st] = 1

                print("\n--- Schedule Summary by Status ---")
                print("-" * 35)
                for st, total in count_status.items():
                    print(f"- {st:<12}: {total} schedule(s)")
                print(f"Total Schedules: {len(schedule_data)}\n")

        elif choice == "5":
            break

        else:
            print("⚠ Invalid option, please enter a number from 1-5.")

# 2. MENU CREATE (TAMBAH JADWAL BARU)
#-----------------------------------------------------------------------
def menu_create():
    print("\n➕ ADD NEW SERVICE SCHEDULE")
    while True:
        new_id = input("Enter New Schedule ID (example : IDS006): ").strip().upper()
        if new_id in schedule_data:
            print("⚠ Schedule ID already exists! Please use another ID.")
        elif new_id == "":
            print("⚠ Schedule ID cannot be empty.")
        else:
            break

    customer_name = input("Customer Name: ").strip().capitalize()
    pest_category = input("Pest Category (Termite/Rodent/Cockroach/Mosquito): ").strip().capitalize()
    treatment_method = input("Treatment Method: ").strip().capitalize()
    due_date = input("Due Date (YYYY-MM-DD): ").strip()
    technician = input("Technician Name: ").strip().capitalize()

    valid_status = ["Planned", "Process", "Completed", "Cancel"]
    while True:
        status = input("Status (Planned/Process/Completed/Cancel): ").strip().capitalize()
        if status in valid_status:
            break
        else:
            print("⚠ Invalid Status! Choose: Planned, Process, Completed, or Cancel")

    confirm = input('\nSave this schedule? (y/n): ').strip().lower()
    if confirm == "y":
        schedule_data[new_id] = {
            "customer_name": customer_name,
            "pest_category": pest_category,
            "treatment_method": treatment_method,
            "due_date": due_date,
            "technician": technician,
            "status": status
        }
        print(f"✅ Schedule '{new_id}' successfully saved!")
        show_table(schedule_data)
    else:
        print("❌ Data was not saved.")
    
    again = input("Add another schedule? (y/n): ").strip().lower()
    if again == "y":
        menu_create()

# 3. MENU UPDATE (UBAH DATA JADWAL)
#-----------------------------------------------------------------------
def menu_update():
    print("\n✏ UPDATE SERVICE SCHEDULE")
    while True:
        target_id = input("Enter Schedule ID to update (example: IDS001): ").strip().upper()
        if target_id in schedule_data:
            show_table({target_id: schedule_data[target_id]})

            continue_update = input("Continue updating this schedule? (y/n): ").strip().lower()
            if continue_update != "y":
                break

            print("""
1. customer_name
2. pest_category
3. treatment_method
4. due_date
5. technician
6. status
            """)

            col_map = {
                    "1": "customer_name",
                    "2": "pest_category",
                    "3": "treatment_method",
                    "4": "due_date",
                    "5": "technician",
                    "6": "status"
            }
            
            col_choice = input("Enter column number (1-6): ").strip()
            if col_choice not in col_map:
                print("⚠ Invalid column choice.")
                break
            
            col_name = col_map[col_choice]
            new_value = input(f"Enter new value for {col_name}: ").strip()
            
            if col_name in ["customer_name", "treatment_method"]:
                new_value = new_value.title()
            elif col_name in ["pest_category", "technician"]:
                new_value = new_value.capitalize()
            elif col_name == "status":
                new_value = new_value.capitalize()
                if new_value not in ["Planned", "Process", "Completed", "Cancel"]:
                    print("⚠ Invalid status! Update cancelled.")
                    break
            
            confirm = input("Save changes? (y/n): ").strip().lower()
            if confirm == "y":
                schedule_data[target_id][col_name] = new_value
                print(f"✅ Schedule '{target_id}' successfully updated!")
                show_table({target_id: schedule_data[target_id]})
            else:
                print("❌ Update cancelled")
        else:
            print(f"⚠ Schedule ID '{target_id}' not found!")
        
        again = input("Update another schedule? (y/n): ").strip().lower()
        if again != "y":
            break

# 4. MENU DELETE (HAPUS DATA JADWAL)
#-----------------------------------------------------------------------
def menu_delete():
    print("\n🗑 DELETE SERVICE SCHEDULE")
    while True:
        del_id = input("Enter Schedule ID to Delete (example: IDS005): ").strip().upper()
        if del_id in schedule_data:
            show_table({del_id: schedule_data[del_id]})

            confirm = input(f"Are you sure you want to delete '{del_id}'? (y/n): ").strip().lower()
            if confirm == "y":
                del schedule_data[del_id]
                print(f"✅ Schedule '{del_id}' successfully deleted!")
                if len(schedule_data) > 0:
                    show_table(schedule_data)
            else:
                print(f"❌ Delete cancelled.")
        else:
            print(f"⚠ Schedule ID '{del_id}' not found")

        again = input("Delete another schedule? (y/n): ").strip().lower()
        if again != "y":
            break


main_menu()

    

