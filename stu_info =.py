stu_info = []

def print_menu():
    print('=' * 30)
    print('Student Management System V10.0')
    print('1. Add Student Information')
    print('2. Delete Student Information')
    print('3. Edit Student Information')
    print('4. Query all student information')
    print('0. Exit the system')
    print('=' * 30)


def add_stu_info():
    new_name = input('Please enter the new students name:')
    new_sex = input('Please enter the new students gender:')
    new_phone = input('Please enter the new students mobile number:')

    new_info = dict()
    new_info['name'] = new_name
    new_info['sex'] = new_sex
    new_info['phone'] = new_phone

    stu_info.append(new_info)
    print('Student added successfully!')


def del_stu_info(student):
    if len(student) != 0:
        del_num = int(input('Please enter the ID number of the student you want to delete:'))

        if 1 <= del_num <= len(student):
            del student[del_num - 1]
            print('Student deleted successfully!')
        else:
            print('Invalid student ID!')
    else:
        print('The student information table is empty')


def modify_stu_info():
    if len(stu_info) != 0:
        stu_id = int(input('Please enter the student ID to modify:'))

        if 1 <= stu_id <= len(stu_info):
            new_name = input('Please enter the student name to modify:')
            new_sex = input('Please enter the new gender:(M/F)')
            new_phone = input('Please enter the new phone number:')

            stu_info[stu_id - 1]['name'] = new_name
            stu_info[stu_id - 1]['sex'] = new_sex
            stu_info[stu_id - 1]['phone'] = new_phone

            print('Student information updated successfully!')
        else:
            print('Invalid student ID!')
    else:
        print('The student information table is empty')


def show_stu_info():
    print('Student Information is as follows:')
    print('=' * 30)
    print('No. Name  Gender   Phone Number')

    i = 1
    for tempInfo in stu_info:
        print("%d    %s   %s   %s" % (i, tempInfo['name'], tempInfo['sex'], tempInfo['phone']))
        i += 1


def main():
    while True:
        print_menu()
        key = input("Please enter the number corresponding to the function:")

        if key == '1':
            add_stu_info()

        elif key == '2':
            del_stu_info(stu_info)

        elif key == '3':
            modify_stu_info()

        elif key == '4':
            show_stu_info()

        elif key == '0':
            quit_confirm = input('Are you sure you want to quit? (yes/no): ').lower()

            if quit_confirm == 'yes':
                break
            elif quit_confirm == 'no':
                continue
            else:
                print('Please enter yes or no!')

        else:
            print('Invalid input!')


main()