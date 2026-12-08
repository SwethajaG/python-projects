userDetails = {'name':['swethaja'],
                'emailid':['swethajagp@gmail.com'],
                'password':['swe']
            }

def main():
    print('*'*40)
    print('Welcome to Email Login Page')
    print('*'*40)

    print('1.New Registration \n2.User Login ')
    choice = int(input('Enter Your Choice : '))

    if choice == 1:
        createUser()
    elif choice == 2:
        name = str(input('Enter User Name : '))
        password = str(input('Enter Your Password : '))
        if password != '' and name != '':
            userCheck(password,name)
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
            print('Account Created Succesfully !')
    else:
        print('Password Mismatch')

def userCheck(password,name):
    if password in userDetails.get('password'):
        print('Login Successfully ! ')
        print('*'*40)
        print('Welcome to Home Page' , name)
        print('*'*40)
    elif  password == '':
        print('Enter a Password ')
    else:
        print('Incorrect Password')
        resetchoice = str(input('Forget Password! \nDo you want to reset password (y/n): '))
        if resetchoice == 'y':
            passwordReset()
        

def passwordReset():
    resetpin = int(input('Enter the 4 digit code sent to you Mail ID : '))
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