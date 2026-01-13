from django.shortcuts import render
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import RegisterSerializer,StripeCustomerSerializer
import os
from.models import Resume
from django.conf import settings
from django.http import HttpResponseRedirect
from django.shortcuts import render
from rest_framework.parsers import MultiPartParser
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth import logout
import openai
import PyPDF2
# import docx2txt
from django.http import HttpResponse
from django.http import JsonResponse
from.test import docx_creater,docx_creater_german
from rest_framework_simplejwt.token_blacklist.models import OutstandingToken, BlacklistedToken
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.generics import GenericAPIView
from rest_framework.response import Response
from rest_framework import permissions
from rest_framework.authtoken.models import Token
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import Flow
from googletrans import Translator
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import Flow
from google.oauth2 import id_token
from django.urls import reverse
from rest_framework.views import APIView
from rest_framework.response import Response
from django.conf import settings
from social_django.utils import load_strategy
from django.shortcuts import redirect
from django.db.models.functions import TruncDate
from rest_framework import generics
from .models import Resume
from .serializers import ResumeSerializer
from datetime import date, timedelta
from django.db.models import Q
from django.utils.timezone import now
from authlib.integrations.django_client import OAuth
from django.contrib.auth import login
from.models import StripeCustomer
from rest_framework.decorators import api_view,permission_classes
import stripe
from datetime import datetime, timedelta
from django.utils import timezone
from datetime import datetime, timedelta
from.models import User
import datetime
from django.views.decorators.csrf import csrf_exempt
from.serializers import UserSerializer
from django.core.mail import send_mail
oauth = OAuth()

# replace hardcoded stripe keys with environ lookups (fall back to Django settings where available)
stripe_keys = {
    "secret_key": os.getenv("STRIPE_SECRET_KEY", getattr(settings, "STRIPE_SECRET_KEY", "")),
    "publishable_key": os.getenv("STRIPE_PUBLISHABLE_KEY", getattr(settings, "STRIPE_PUBLISHABLE_KEY", "")),
    "essential_price_id": os.getenv("STRIPE_PRICE_ESSENTIAL", "price_1N5kjXEkh9x9ggwnkeB6cfz3"),
    "pro_price_id": os.getenv("STRIPE_PRICE_PRO", "price_1N5kk7Ekh9x9ggwn9EtmKH6R"),
    "ultimate_price_id": os.getenv("STRIPE_PRICE_ULTIMATE", "price_1N5klPEkh9x9ggwnWW2K1Blc"),
    "premium_price_id": os.getenv("STRIPE_PRICE_PREMIUM", "price_1N5ntREkh9x9ggwnCfYeUCii"),
    "endpoint_secret": os.getenv("STRIPE_ENDPOINT_SECRET", ""),
}

class RegisterView(APIView):
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            email = serializer.data.get('email')
            # to_email = [email]

            # subject="Payment successful",
            # message=f"Thank you for Registration!",
            # from_email="aayushigupta.linuxbean@gmail.com",
            # send_mail(subject, message, from_email, to_email, fail_silently=False)
            # send_mail(
            #     subject="Payment successful",
            #     message=f"Thank you for Registration!",
            #     from_email="vijendra.linuxbean@gmail.com",
            #     recipient_list=[email],
            #     fail_silently=False,
            # )
            data = {
                "message": "successfully registered",
                "data": serializer.data,
            }
            return Response(data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
class User_Resume_View(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        user = request.user
        id = user.id
        data = Resume.objects.filter(user=id)
        return Response({'data': data.values()}, headers={'Access-Control-Allow-Origin': '*'} ,status=status.HTTP_200_OK)




   
class DownloadResume(APIView):  
    # permission_classes = [IsAuthenticated]
    def get(self,request,pk):
        id = pk
        data = Resume.objects.get(id=id)
        
        user = User.objects.get(id = data.user.id)
        print(user)
        print(user.company_name)
        print(user.resume_logo)
        print(user.email)
        print(user.phone_no)
    
        

        res = docx_creater(data.email, data.phone_number, data.name,data.address, data.date_of_birth, data.experience, data.education, data.skills, data.training, data.languages,user.company_name,user.resume_logo,user.email,user.phone_no)
        return res 


class Download_resume_germany(APIView):
    permission_classes = [IsAuthenticated]
    def get(self,request,pk):
        # id = request.data['id']
        id = pk
        data = Resume.objects.get(id=id)
        user = User.objects.get(id = data.user.id)
        
        translator = Translator()
        email = translator.translate(data.email, src='en', dest='de').text
        
        phone_number = translator.translate(data.phone_number, src='en', dest='de').text
        name = translator.translate(data.name, src='en', dest='de').text
        address = translator.translate(data.address, src='en', dest='de').text
        
        date_of_birth = translator.translate(data.date_of_birth, src='en', dest='de').text
        experience = translator.translate(data.experience, src='en', dest='de').text
        education = translator.translate(data.education, src='en', dest='de').text
        skills = translator.translate(data.skills, src='en', dest='de').text
        training = translator.translate(data.training, src='en', dest='de').text
        
        # company_name = translator.translate(user.company_name, src='en', dest='de').text
        
        # resume_logo = translator.translate(user.resume_logo, src='en', dest='de').text
        
        email1 = translator.translate(user.email, src='en', dest='de').text
        print(email1,"aaysuhi")
        phone_no = translator.translate(user.phone_no, src='en', dest='de').text
        
        languages = translator.translate(data.languages, src='en', dest='de').text
        res = docx_creater_german(email, phone_number, name, address, date_of_birth, experience, education, skills, training,languages,user.company_name,user.resume_logo,email1,phone_no)
        return res

class userlogowebsiteget(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        try:
            user = User.objects.get(id=user.id)
            print(user.resume_logo)
            user_data = {
                'resume_logo': str(user.resume_logo),
                'company_name':user.company_name,
                'name':user.username,
                'phone_no':user.phone_no,
            }
            return Response(user_data, status=status.HTTP_200_OK)
        except User.DoesNotExist:
            print("User does not exist")
            return Response(status=status.HTTP_400_BAD_REQUEST)

class UploadResume(APIView):
    parser_classes = [MultiPartParser]
    permission_classes = [IsAuthenticated]
    def post(self, request):
        if 'resume' not in request.FILES:
            return Response({'error': 'No resume found.'}, status=status.HTTP_400_BAD_REQUEST)
        try: 

            directory_path = '/home/aayushi/Desktop/Final_Resume_Project1/Resume_Project/uploads/'
            for file in os.listdir(directory_path):
                file_path = os.path.join(directory_path, file)
                if os.path.isfile(file_path):  
                    os.remove(file_path)  
            resume = request.FILES['resume']
            print(resume,"aayushi")
            user1=request.user
            company_name = request.data['company_name']
            resume_logo = request.FILES['resume_logo']
            match = User.objects.get(id=user1.id)
            match.company_name=company_name
            match.resume_logo=resume_logo
            
            match.save() 
            file_path = os.path.join(settings.MEDIA_ROOT, resume.name)
            with open(file_path, 'wb+') as destination:
                for chunk in resume.chunks():
                    destination.write(chunk)
            text = self.extract_text(file_path)
            data = self.openai_formatter(text, file_path)
            merged_dict = self.merge_data(data)
            user = Resume.objects.create(user=user1,
                name=merged_dict.get('Name', ''),
                email=merged_dict.get('Email', ''),
                address=merged_dict.get('City', ''),
                phone_number=merged_dict.get('Phone Number', ''),
                education=merged_dict.get('Education', ''),
                experience=merged_dict.get('Experience', ''),
                skills=merged_dict.get('Skills', ''),
                date_of_birth=merged_dict.get('Birthyear', ''),
                languages=merged_dict.get('Languages', ''),
                training=merged_dict.get('Training', '')
            )
    
            
            user.save()
            
            return Response({'success': True}, status=status.HTTP_200_OK)

                    
                
        except:
            resume = request.FILES['resume']
            print(resume,"aayushi")
            user1=request.user
            company_name = request.data['company_name']
            resume_logo = request.FILES['resume_logo']
            match = User.objects.get(id=user1.id)
            match.company_name=company_name
            match.resume_logo=resume_logo
            
            match.save()

            file_path = os.path.join(settings.MEDIA_ROOT, resume.name)
            with open(file_path, 'wb+') as destination:
                for chunk in resume.chunks():
                    destination.write(chunk)
            text = self.extract_text(file_path)
            data = self.openai_formatter(text, file_path)
            merged_dict = self.merge_data(data)
            user = Resume.objects.create(user=user1,
                name=merged_dict.get('Name', ''),
                email=merged_dict.get('Email', ''),
                address=merged_dict.get('City', ''),
                phone_number=merged_dict.get('Phone Number', ''),
                education=merged_dict.get('Education', ''),
                experience=merged_dict.get('Experience', ''),
                skills=merged_dict.get('Skills', ''),
                date_of_birth=merged_dict.get('Birthyear', ''),
                languages=merged_dict.get('Languages', ''),
                training=merged_dict.get('Training', '')
            )
            
            user.save()
            
            return Response({'success': True}, status=status.HTTP_200_OK)

    def extract_text(self, file_path):
        if file_path.endswith(".pdf"):
            with open(file_path, 'rb') as pdf_file:
                reader = PyPDF2.PdfFileReader(pdf_file)
                text = ""
                for page in reader.pages:
                    text += page.extractText()
            return text
        else:
            return ""

    def openai_formatter(self, raw_text, filename):
        # read OpenAI API key from environment or Django settings
        openai.api_key = os.getenv("OPENAI_API_KEY", getattr(settings, "OPENAI_API_KEY", ""))
        prompt = f"""Find the following information from the resume {filename}: Name, Email, Phone Number, Education, Skills, Experience, City, Birthyear, Salary, Languages, Training\nwrite Education and Experience formatted as "Experience: [period:title:description];[period:title:description];[period:title:description]"\nremember ';' and ':' should be placed same as example because I need to process text further\nkeep Name, Email, Phone Number, City, Birthyear, Salary, Languages, Training formated as "Skill: skill1, skill2, skill3"\nwrite each field in seperate line\nwrite all the information in english\nResume Text:\n{raw_text}"""
        # prompt = f'''Find the following information from the resume {filename}: Name, Email, Phone Number, Education, Skills, Experience, City, Birthyear, Salary, Languages, Training\nwrite Education and Experience formatted as "Experience: [period:title:description];[period:title:description];[period:title:description]"\nremember ';' and ':' should be placed same as example because I need to process text further\nkeep Name, Email, Phone Number, Address, Date of Birth, Salary, Languages, Training formated as "Skill: skill1, skill2, skill3"\nwrite each field in seperate line\nwrite all the information in english and write "N/A" in empty fields\nResume Text:\n{raw_text}'''
        completions = openai.Completions.create(
            engine="text-davinci-003",
            prompt=prompt,
            max_tokens=2000,
            temperature=0.3,
        )
        reformatted_text = completions["choices"][0]["text"]
        with open("reformatted.txt", "w") as f:
            f.write(reformatted_text)
        return reformatted_text

    def merge_data(self, data):
        merged_dict = {}
        with open("reformatted.txt", 'r', encoding = "utf-8") as f:
            text = f.readlines()
            for elem in text:
                if ':' in elem:
                    count = elem.index(':')
                    title = elem[0:count]
                    val = elem[count+1:].strip()
                    merged_dict[title] = val
        f.close()
        return merged_dict
    

@csrf_exempt 
def google(request):
    # use environment variables for Google OAuth; fall back to settings if provided
    GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID", getattr(settings, "GOOGLE_CLIENT_ID", ""))
    GOOGLE_CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET", getattr(settings, "GOOGLE_CLIENT_SECRET", ""))
    CONF_URL = 'https://accounts.google.com/.well-known/openid-configuration'
    oauth.register(
        name='google',
        client_id=GOOGLE_CLIENT_ID,
        client_secret=GOOGLE_CLIENT_SECRET,
        server_metadata_url=CONF_URL,
        client_kwargs={
            'scope': 'openid email profile'
        }
    )
    redirect_uri = request.build_absolute_uri(reverse('google_auth'))
    print(redirect_uri,"aaysuh")
    return oauth.google.authorize_redirect(request, redirect_uri)
 

@csrf_exempt 
def authorization(request):
    token = oauth.google.authorize_access_token(request)
    print(token)
    user = oauth.google.parse_id_token(token,None)
    print(user)
    useremail = ''
    username = ''
    userexists = False
    useremail = user.email if user.email!='' and user.email!=None else useremail 
    username = user.given_name if user.given_name!='' and user.given_name!=None else username 
    userexists  =   User.objects.filter(email=useremail).first()
    print("Test",userexists)
    if userexists is None:
        userdata = User(username=username,email=useremail)
        userdata.set_password('password')
        userdata.save()
    else: 
        print("User Already Exists")
        print("User Last Login Updated")
    userlogin  = User.objects.filter(email=useremail).first()   
    login(request,userlogin)     
    return redirect('/register')

stripe.api_key = settings.STRIPE_SECRET_KEY
class CreactStripeCheckoutSessionEssential(APIView):
    permission_classes = [IsAuthenticated]
    def post(self,request):
        user = request.user
        print(user)
        # try:
        user = User.objects.get(id = user.id)
        checkout_session = stripe.checkout.Session.create(
        
        line_items=[
            {
               
                "price": stripe_keys["essential_price_id"],
                'quantity': 1,
            },
        ],
        mode='subscription',
        success_url=settings.SITE_URL+ '?success=true',
        cancel_url=settings.SITE_URL+ '?cancel=true',
        client_reference_id=user.id,
        payment_method_types=["card"],
        
        metadata={ "planname": 'essential'}
    )
        print(checkout_session)
        return redirect(checkout_session.url, code=303)
      

class CreactStripeCheckoutSessionPro(APIView):
    permission_classes = [IsAuthenticated]
    def post(self,request):
        user = request.user
        print(user)
        # try:
        user = User.objects.get(id = user.id)
        checkout_session = stripe.checkout.Session.create(
        
        line_items=[
            {
              
                "price": stripe_keys["pro_price_id"],
                'quantity': 1,
            },
        ],
        mode='subscription',
        success_url=settings.SITE_URL+ '?success=true',
        cancel_url=settings.SITE_URL+ '?cancel=true',
        client_reference_id=user.id,
        payment_method_types=["card"],
       
        metadata={ "planname": 'pro'}
    )
        print(checkout_session)
        return redirect(checkout_session.url, code=303)
    
class CreactStripeCheckoutSessionUltimate(APIView):
    permission_classes = [IsAuthenticated]
    def post(self,request):
        user = request.user
        print(user)
        
        user = User.objects.get(id = user.id)
        
        checkout_session = stripe.checkout.Session.create(
        
        line_items=[
            {
               
                "price": stripe_keys["ultimate_price_id"],
                'quantity': 1,
               
            },
        ],
        mode='subscription',
        success_url=settings.SITE_URL+ '?success=true',
        cancel_url=settings.SITE_URL+ '?cancel=true',
        client_reference_id=user.id,
        payment_method_types=["card"],
        currency="USD",
        metadata={ "planname": 'Ultimate'}
    )
        print(checkout_session)
        return redirect(checkout_session.url, code=303)

@csrf_exempt
def stripe_webhook_view(request):
    payload = request.body
    sig_header = request.headers.get("Stripe-Signature")
    event = None
    try:
        event = stripe.Webhook.construct_event(
        payload, sig_header, stripe_keys["endpoint_secret"]
        )
    except ValueError as e:
        # Invalid payload
        return Response(status=400)
    except stripe.error.SignatureVerificationError as e:
        # Invalid signature
        return Response(status=400)
    try:

        if event['type'] == 'checkout.session.completed':
            session = event['data']['object']
            print(session.metadata)
            print("SSS")
                # handle_checkout_session(session)

            print(session)
    except:
        print("Not exists")  
        # handle_checkout_session(session)
    # Handle the checkout.session.completed event
    if event["type"] == "customer.subscription.updated":   
        session = event["data"]["object"] 
        #res = not bool(session.metadata)
       
        try: 
            if event["data"]['previous_attributes']['status']!="incomplete": 
                print("Not exists")   
        except:
           print(session)
    return HttpResponse(status=200)

       
def handle_checkout_session(session):
    # here you should fetch the details from the session and save the relevant information
    # to the database (e.g. associate the user with their subscription)
    usersubscribed  =   db.session.query(StripeCustomer).filter_by(user_id=session.client_reference_id).first()
    if usersubscribed is None:
        usersubscribeddata = StripeCustomer(user_id=session.client_reference_id,stripeCustomerId=session.customer,stripeSubscriptionId=session.subscription,planname=session.metadata.planname)
        db.session.add(usersubscribeddata)
        db.session.commit()
    else: 
        print("User Already Subscribed")



import datetime
class Subscription_view(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        user = request.user
        current_date = datetime.datetime.now().date()
        future_date = current_date + timedelta(days=30)
        planname = request.data['planname']
        if planname == "Starter":
            cv_limit = 3
        elif planname == "Essential":
            cv_limit = 25
        elif planname == "Pro":
            cv_limit = 50
        elif planname == "Ultimate":
            cv_limit = -1  # Set the appropriate value for unlimited CV limit
        else:
            cv_limit = 0
        # StripeCustomer.objects.filter(user=user).delete()
        cv_count = User.objects.get(id=user.id)
        cv_count.cv_count = 0
        cv_count.save()

        sub = StripeCustomer.objects.create(user=user, planname=planname, start_date=current_date, end_date=future_date, cv_limit=cv_limit)
        sub.save()
        
        response = HttpResponse(sub)
        return response

