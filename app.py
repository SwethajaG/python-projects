userDetails = {'name':['swethaja'],
                'emailid':['swethajagp@gmail.com'],
                'password':['swetha@123']
            }


def main():
    print('*'*50)
    print('Welcome to Email Login Page')
    print('*'*50)
    print('1.New Registration \n2.User Login ')
    choice = int(input('Enter Your Choice : '))

    if choice == 1:
        createUser()

    elif choice == 2:
        name = str(input('Enter User Name : '))
        password = str(input('Enter Your Password : '))
        if password != '' and name != '':
            userCheck(password)

    else:
        print('Invalid choice ')
    
def createUser():
    userName = input('Enter User Name :')
    emailId = input('Enter Email ID : ')
    password = str(input('Enter your Password : '))
    confpassword = str(input('Confirm your Password : '))
    if password == confpassword:
            print('User Created successfully')
            userDetails['name'].append(userName)
            userDetails['emailid'].append(emailId)
            userDetails['password'].append(password)
            print(userDetails)
    else:
        print('Password Mismatch')

def userCheck(password):
    if password in userDetails.get('password'):
        print('Login Successfully ! ')
        print('*'*30)
    elif  password == '':
        print('Enter a Password ')
    else:
        print('Incorrect Password')
        resetchoice = str(input('Do you want to reset password (y/n): '))
        if resetchoice == 'y':
            passwordReset()
        

def passwordReset():
    resetpin = int(input('Enter the digit code sent to you mailid : '))
    if resetpin == 1234:
        newpassword = str(input('Enter a new password : '))
        confirmpassword = str(input('Confirm your password : '))
        if newpassword == confirmpassword:
            userDetails['password'] = newpassword
            print('Password changed succesfully! ')
        else:
            print('Password Mismatch')
    else:
        print('Invaild Pin')


if __name__ == '__main__':
    main()