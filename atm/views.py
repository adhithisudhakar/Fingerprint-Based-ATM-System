from django.shortcuts import render, redirect
from django.http import HttpResponse, HttpResponseRedirect
from django.template import loader
from atm.models import Users,Login,Setting,Help,Accountdetails,Payment
from django.core.files.storage import FileSystemStorage
import cv2
import numpy as np
from skimage.metrics import structural_similarity as ssim


  
def signup(request):
  template = loader.get_template('signup.html')
  return HttpResponse(template.render({}, request))
def addrecord2(request):
    if request.method == 'POST':
       request_file = request.FILES['fingerprint'] if 'fingerprint' in request.FILES else None
    if request_file:
        # save attached file

        # create a new instance of FileSystemStorage
        fs = FileSystemStorage()
        file = fs.save(request_file.name, request_file)
        # the fileurl variable now contains the url to the file. This can be used to serve the file when needed.
        fileurl = fs.url(file)
        x = request.POST['username']
        y = request.POST['email']
        z = request.POST['pin']
        image= request_file.name
        print("x",x)
        print("y",y)
        print("z",z)
        print("image",image)
        Signup_data = Users(username=x,email=y,pin=z,fingerprint=image)
        Signup_data.save()
    else:
        print("wrong")
    template = loader.get_template('login.html')
    return HttpResponse(template.render({}, request))

def login(request):
  template = loader.get_template('login.html')
  return HttpResponse(template.render({}, request))
def preprocess_image(image_path):
    image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)  # Convert to grayscale
    image = cv2.resize(image, (300, 150))  # Resize for consistency
    _, binary_image = cv2.threshold(image, 128, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)  # Binarize the image
    return binary_image


# Function to calculate similarity score
def calculate_similarity(image1, image2):
    # Compute Structural Similarity Index (SSIM)
    score, _ = ssim(image1, image2, full=True)
    return score

def addrecord(request):
    similarity_score = None 
    threshold = 0.75 
    response = HttpResponseRedirect('/login/')
    
    if request.method == 'POST':
        email = request.POST.get('email')
        pin = request.POST.get('pin')
        
        # Check if fingerprint is uploaded
        if 'fingerprint' not in request.FILES:
            print("Error: No fingerprint uploaded.")
            return HttpResponseRedirect('/login/')
        
        fingerprint = request.FILES['fingerprint']
        
        print("email:", email)
        print("pin:", pin)
        print("fingerprint:", fingerprint)
        
        # Retrieve user data based on email and pin
        Login_data = Users.objects.filter(email=email, pin=pin).first()
        
        if Login_data:
            # Process the uploaded fingerprint image
            fs = FileSystemStorage()
            file = fs.save(fingerprint.name, fingerprint)  # Save the fingerprint file
            request_file_path = fs.url(file)  # Get the file URL
            
            # Load reference and test signatures
            reference_signature_path = f"./media/image/{Login_data.fingerprint}"  # Path to reference signature
            test_signature_path = f"./media/image/{fingerprint.name}"  # Path to test signature
            
            reference_signature = preprocess_image(reference_signature_path)
            test_signature = preprocess_image(test_signature_path)
            
            # Ensure both images have the same size
            if reference_signature.shape != test_signature.shape:
                print("Error: Images must have the same dimensions for comparison.")
            else:
                # Calculate similarity score
                similarity_score = calculate_similarity(reference_signature, test_signature)
                
                # Display the results
                print(f"Similarity Score: {similarity_score:.2f}")
                
                if similarity_score >= threshold:
                    print("Signatures match.")
                    template = loader.get_template('profile.html')
                    response = HttpResponse(template.render({}, request))

                    # Set cookies for user data before sending the response
                    response.set_cookie('id', Login_data.id)  # Store user ID in cookie
                    response.set_cookie('email', Login_data.email, max_age=3600)  # Store email in cookie
                    response.set_cookie('fingerprint', Login_data.fingerprint)  # Store fingerprint in cookie
                else:
                    print("Signatures do not match.")
                    template = loader.get_template('login.html')
                    response = HttpResponse(template.render({}, request))
                    response.set_cookie('email', Login_data.email, max_age=3600)  # Store email in cookie
        else:
            print("Invalid login credentials.")
            response = HttpResponseRedirect('/login/')
        
        return response  # Return the response after setting cookies and template
    
    else:
        # If the method is not POST, redirect to login page
        print("Invalid request method.")
        return HttpResponseRedirect('/login/')


    #settings#help page contents
def privacy(request):
  settingdata = Setting.objects.filter().first()
  mymembers =Help.objects.filter(type="privacy",status=1).first()
  templates = loader.get_template('helps.html')
  context = {
    'mymembers': mymembers,
    'settingdata':settingdata
  }
  return HttpResponse(templates.render(context, request))
def contact(request):
  settingdata = Setting.objects.filter().first()
  mymembers =Help.objects.filter(type="contactus").first()
  templates = loader.get_template('helps.html')
  context = {
    'mymembers': mymembers,
    'settingdata':settingdata
  }
  return HttpResponse(templates.render(context, request))
def about(request):
  settingdata = Setting.objects.filter().first()
  mymembers =Help.objects.filter(type="normal").first()
  templates = loader.get_template('about.html')
  context = {
    'mymembers': mymembers,
    'settingdata':settingdata
  }
  return HttpResponse(templates.render(context, request))  



#helps
def accounts(request):
  cookie_value = request.COOKIES.get('email')
  if not cookie_value:
        # If the cookie is empty or does not exist, redirect to the home page
        return redirect('/front/') 
  template = loader.get_template('content.html')
  return HttpResponse(template.render({}, request))
def accountrecord(request):
    if request.method == 'POST':
        x = request.POST['ifsc']
        y = request.POST['accountno']
        z = request.POST['bankname']
        print("x",x)
        print("y",y)
        print("z",z)
        Account_data = Accountdetails(ifsc=x,accountno=y,bankname=z)
        Account_data.save()
    template = loader.get_template('payment.html')
    return HttpResponse(template.render({}, request))      
def payments(request):
  cookie_value = request.COOKIES.get('email')
  if not cookie_value:
        # If the cookie is empty or does not exist, redirect to the home page
        return redirect('/front/')
  template = loader.get_template('payment.html')
  return HttpResponse(template.render({}, request))

def paymentrecord(request):
  if request.method == 'POST':
    x = request.POST['enteramount']
    z= request.FILES['fingerprint']
    print("x",x)
    print("z",z)
    email =request.COOKIES.get('email')
    if not email:
           return HttpResponse("Error: No email provided.", status=400)
    Login_data=Users.objects.filter(email=email).first()
    if not Login_data:
            return HttpResponse("Error: User not found.", status=404)
    if Login_data:
      # Load and preprocess reference and test signature images
      request_file = request.FILES['fingerprint'] if 'fingerprint' in request.FILES else None
      fs = FileSystemStorage()
      file = fs.save(request_file.name, request_file)
      reference_signature_path ="./media/image/"+Login_data.fingerprint  # Path to reference signature
      test_signature_path ="./media/image/"+request_file.name  # Path to test signature

      reference_signature = preprocess_image(reference_signature_path)
      test_signature = preprocess_image(test_signature_path)

      # Ensure both images have the same size
      if reference_signature.shape != test_signature.shape:
          print("Error: Images must have the same dimensions for comparison.")
      else:
      # Calculate similarity score
        similarity_score = calculate_similarity(reference_signature, test_signature)

      # Display the results
      print(f"Similarity Score: {similarity_score:.2f}")

      # Decide if the signatures match based on a threshold
      threshold = 0.75  # Define your similarity threshold
      if similarity_score >= threshold:
        print("Signatures match.")
        get_user_id = request.COOKIES.get("id")
        Payment_data = Payment(enteramount=x,user_id=get_user_id)
        Payment_data.save()
        template = loader.get_template('paymentsucess.html')
        return HttpResponse(template.render({}, request))
      else:
         print("Signatures do not match.")
         template = loader.get_template('paymentunsucess.html')
         return HttpResponse(template.render({}, request))

        
    #template = loader.get_template('home.html')
    #return HttpResponse(template.render({}, request))  

def template(request):       
 if request.method == "POST":
    # if the post request has a file under the input name 'document', then save the file.
    request_file = request.FILES['document'] if 'document' in request.FILES else None
    if request_file:
        # save attached file

        # create a new instance of FileSystemStorage
          fs = FileSystemStorage()
          file = fs.save(request_file.name, request_file)
        # the fileurl variable now contains the url to the file. This can be used to serve the file when needed.

          fileurl = fs.url(file)
 return render(request, "template.html")
def templaterecord(request):
  template = loader.get_template('home.html')
  return HttpResponse(template.render({}, request))  
def viewtransaction(request):
  Account_data=Accountdetails.objects.filter().all()
  payment_data=Payment.objects.all()
  templates = loader.get_template('viewtransaction.html')
  context = {
    'payment_data':payment_data,
    'Account_data':Account_data,
  


  }
  return HttpResponse(templates.render(context, request))
def profile(request):
  cookie_value = request.COOKIES.get('email')
  if not cookie_value:
        # If the cookie is empty or does not exist, redirect to the home page
        return redirect('/front/') 
  template = loader.get_template('profile.html')
  return HttpResponse(template.render({}, request))
def front(request):
  template = loader.get_template('front.html')
  return HttpResponse(template.render({}, request))  
def index(request):
  template = loader.get_template('index.html')
  return HttpResponse(template.render({}, request))    
